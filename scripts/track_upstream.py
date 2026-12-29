#!/usr/bin/env python3
"""Central upstream tracker for tzhazuma's Android ports and Homebrew reimplementation.

Pure stdlib. Uses GITHUB_TOKEN / GH_TOKEN (or `gh auth token`) for GitHub REST calls.
Updates .upstream-state.json, writes upstream-report.md, and optionally maintains ONE
open GitHub issue with label `upstream-tracking` (edits in place, never daily spam).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

API = "https://api.github.com"
UA = "android-ports-upstream-tracker/1.0"
ISSUE_TITLE = "[Upstream] 定时上游跟踪报告"
ISSUE_LABEL = "upstream-tracking"


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def find_gh() -> str | None:
    p = shutil.which("gh")
    if p:
        return p
    cand = pathlib.Path.home() / ".local" / "bin" / "gh"
    return str(cand) if cand.exists() else None


def resolve_token(explicit: str | None = None) -> str | None:
    tok = explicit or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok
    gh = find_gh()
    if gh:
        try:
            r = subprocess.run([gh, "auth", "token"], capture_output=True, text=True, timeout=15)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip()
        except Exception:
            pass
    return None


class Client:
    def __init__(self, token: str | None, sync_token: str | None = None):
        self.token = token
        self.sync_token = sync_token or token

    def request(self, url: str, method: str = "GET", payload: Any = None,
                token: str | None = None, raw: bool = False, allow_404: bool = False,
                timeout: int = 40):
        headers = {"User-Agent": UA}
        tok = token if token is not None else self.token
        if tok:
            headers["Authorization"] = f"Bearer {tok}"
        if url.startswith(API):
            headers["Accept"] = "application/vnd.github.raw+json" if raw else "application/vnd.github+json"
            headers["X-GitHub-Api-Version"] = "2022-11-28"
        is_compare = "/compare/" in url
        max_attempts = 2 if is_compare else 4
        per_timeout = 30 if is_compare else timeout
        last_err = ""
        for attempt in range(max_attempts):
            cmd = [
                "curl", "-sS", "--max-time", str(per_timeout),
                "-X", method, "-w", "\n%{http_code}",
            ]
            for k, v in headers.items():
                cmd += ["-H", f"{k}: {v}"]
            if payload is not None:
                cmd += ["-H", "Content-Type: application/json", "--data-binary", json.dumps(payload)]
            cmd.append(url)
            clean_env = dict(os.environ)
            try:
                p = subprocess.run(cmd, capture_output=True, timeout=per_timeout + 10, env=clean_env)
                out = p.stdout.decode("utf-8", errors="replace")
                nl = out.rfind("\n")
                code = int(out[nl + 1:].strip()) if nl >= 0 and out[nl + 1:].strip().isdigit() else 0
                body_txt = out[:nl] if nl >= 0 else out
                if 200 <= code < 300:
                    if raw:
                        return body_txt
                    return json.loads(body_txt) if body_txt.strip() else {}
                last_err = f"HTTP {code} {method} {url}: {body_txt[:250]}"
                if code == 404 and allow_404:
                    return None
                if (code == 0 or code in (429, 500, 502, 503, 504)) and attempt < max_attempts - 1:
                    time.sleep(3 * (attempt + 1))
                    continue
                raise RuntimeError(last_err)
            except subprocess.TimeoutExpired:
                last_err = f"timeout after {per_timeout}s {method} {url}"
                if attempt < max_attempts - 1:
                    time.sleep(2)
                    continue
            except RuntimeError:
                raise
        raise RuntimeError(f"request failed {method} {url}: {last_err}")

    def gh(self, path: str, method: str = "GET", payload: Any = None,
           raw: bool = False, allow_404: bool = False, sync: bool = False):
        url = path if path.startswith("http") else API + path
        return self.request(url, method=method, payload=payload,
                            token=self.sync_token if sync else self.token,
                            raw=raw, allow_404=allow_404)


def parse_cargo_version(text: str | None, subpath_pkg: bool = False) -> str | None:
    if not text:
        return None
    try:
        doc = tomllib.loads(text)
    except Exception:
        m = re.search(r'^\s*version\s*=\s*"([^"]+)"', text, re.M)
        return m.group(1) if m else None
    if subpath_pkg and isinstance(doc.get("package"), dict):
        pv = doc["package"].get("version")
        if isinstance(pv, str) and pv:
            return pv
    ws = doc.get("workspace", {}).get("package", {}).get("version")
    if isinstance(ws, str) and ws:
        return ws
    pkg = doc.get("package", {}).get("version")
    if isinstance(pkg, str) and pkg:
        return pkg
    m = re.search(r'^\s*version\s*=\s*"([^"]+)"', text, re.M)
    return m.group(1) if m else None


def norm_id(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def read_homepage_apps(path: pathlib.Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    txt = path.read_text(encoding="utf-8")
    out: dict[str, dict[str, str]] = {}
    for block in re.findall(r"\{([^{}]*)\}", txt, re.S):
        m = re.search(r'\bid:\s*"([^"]+)"', block)
        if not m:
            continue
        entry = {}
        for field in ("id", "name", "version", "size", "release"):
            mm = re.search(rf'\b{field}:\s*"([^"]*)"', block)
            entry[field] = mm.group(1) if mm else ""
        out[entry["id"]] = entry
    return out


def gh_dir_names(client: Client, repo: str, subdir: str) -> list[str]:
    items = client.gh(f"/repos/{repo}/contents/{subdir}?ref=main", allow_404=True)
    if not isinstance(items, list):
        return []
    return [it["name"] for it in items if it.get("type") == "dir"]


def compare_fork(client: Client, fork_full: str, upstream_full: str, branch: str) -> dict[str, Any]:
    fork_owner, fork_name = fork_full.split("/", 1)
    head_spec = f"{fork_owner}:{fork_name}:{branch}"
    res = client.gh(
        f"/repos/{upstream_full}/compare/{urllib.parse.quote(branch, safe='')}..."
        f"{urllib.parse.quote(head_spec, safe='')}",
        allow_404=True,
    )
    if not res:
        return {"fork": fork_full, "upstream": upstream_full, "branch": branch, "error": "compare unavailable"}
    return {
        "fork": fork_full,
        "upstream": upstream_full,
        "branch": branch,
        "ahead_by": res.get("ahead_by"),
        "behind_by": res.get("behind_by"),
        "status": res.get("status"),
    }


def fetch_github_upstream(client: Client, spec: dict[str, Any]) -> dict[str, Any]:
    repo = spec["repo"]
    info = client.gh(f"/repos/{repo}")
    default_branch = info.get("default_branch", "main")
    branches = spec.get("branches") or [default_branch]
    out: dict[str, Any] = {
        "repo": repo,
        "default_branch": default_branch,
        "html_url": info.get("html_url"),
        "branches": {},
        "release": None,
        "tags": [],
        "cargo_version": None,
        "pin_delta": None,
        "errors": [],
    }
    for b in branches:
        try:
            c = client.gh(f"/repos/{repo}/commits/{urllib.parse.quote(b, safe='')}")
            commit = c.get("commit", {})
            msg = (commit.get("message") or "").splitlines()[0][:120]
            out["branches"][b] = {
                "sha": c.get("sha"),
                "date": commit.get("committer", {}).get("date"),
                "message": msg,
                "url": c.get("html_url"),
            }
        except Exception as e:
            out["errors"].append(f"branch {b}: {e}")
    if spec.get("release", True):
        try:
            rel = client.gh(f"/repos/{repo}/releases/latest", allow_404=True)
            if rel:
                out["release"] = {
                    "tag": rel.get("tag_name"),
                    "name": rel.get("name"),
                    "published_at": rel.get("published_at"),
                    "url": rel.get("html_url"),
                    "prerelease": rel.get("prerelease"),
                }
        except Exception as e:
            out["errors"].append(f"release: {e}")
    if spec.get("tags"):
        try:
            tags = client.gh(f"/repos/{repo}/tags?per_page=5") or []
            out["tags"] = [t.get("name") for t in tags]
        except Exception as e:
            out["errors"].append(f"tags: {e}")
    cargo_paths = spec.get("cargo_paths") or ["Cargo.toml"]
    for cp in cargo_paths:
        try:
            txt = client.gh(
                f"/repos/{repo}/contents/{cp}?ref={urllib.parse.quote(default_branch, safe='')}",
                raw=True, allow_404=True,
            )
            ver = parse_cargo_version(txt, subpath_pkg=("/" in cp))
            if ver:
                out["cargo_version"] = ver
                break
        except Exception:
            continue
    pin = spec.get("pinned_commit")
    b0 = branches[0]
    if pin and b0 in out["branches"] and out["branches"][b0]["sha"]:
        try:
            cmp = client.gh(f"/repos/{repo}/compare/{pin}...{out['branches'][b0]['sha']}", allow_404=True)
            if cmp:
                out["pin_delta"] = {
                    "pinned": pin,
                    "head": out["branches"][b0]["sha"],
                    "commits_since_pin": cmp.get("ahead_by"),
                    "status": cmp.get("status"),
                }
        except Exception as e:
            out["errors"].append(f"pin delta: {e}")
    return out


def fetch_special(client: Client, spec: dict[str, Any]) -> dict[str, Any]:
    if spec["type"] == "gnu_ftp":
        html = client.request(spec["url"], raw=True)
        versions = set(re.findall(r"octave-(\d+\.\d+\.\d+)\.tar", html))
        ordered = sorted(versions, key=lambda s: tuple(int(x) for x in s.split(".")))
        return {"id": spec["id"], "type": "gnu_ftp", "latest_version": ordered[-1] if ordered else None,
                "recent_versions": ordered[-5:], "url": spec["url"]}
    if spec["type"] == "npm":
        pkg = spec["package"]
        url = f"https://registry.npmjs.org/{urllib.parse.quote(pkg, safe='@')}/latest"
        doc = client.request(url)
        return {
            "id": spec["id"], "type": "npm", "package": pkg,
            "version": doc.get("version"),
            "integrity": doc.get("dist", {}).get("integrity"),
            "gitHead": doc.get("gitHead"),
            "url": f"https://www.npmjs.com/package/{urllib.parse.quote(pkg, safe='@')}",
        }
    raise ValueError(f"unknown special source {spec}")


def collect_all(client: Client, manifest: dict[str, Any], root: pathlib.Path,
                sync_forks: bool = False) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []
    current: dict[str, Any] = {
        "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "port_upstreams": [],
        "special_sources": [],
        "craft_catalog": [],
        "forks": [],
        "catalog_error": None,
    }

    # Port upstream specs
    jobs = []
    for entry in manifest.get("port_upstreams", []):
        for spec in entry.get("upstreams", []):
            jobs.append((entry, spec))
    fetched_upstreams: dict[tuple[str, str], dict[str, Any]] = {}

    def run_up(item):
        entry, spec = item
        return entry, spec, fetch_github_upstream(client, spec)

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for fut in cf.as_completed([ex.submit(run_up, j) for j in jobs]):
            entry, spec = None, None
            try:
                entry, spec, data = fut.result()
                fetched_upstreams[(entry["port_repo"], spec["repo"])] = data
                current["port_upstreams"].append({
                    "port_repo": entry["port_repo"],
                    "port_notes": entry.get("notes", ""),
                    **data,
                })
            except Exception as e:
                err = f"upstream fetch failed: {e}"
                errors.append(err)
                log(err)

    # Special sources
    special_specs = [s for e in manifest.get("port_upstreams", []) for s in e.get("special_sources", [])]
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for fut in cf.as_completed([ex.submit(fetch_special, client, s) for s in special_specs]):
            try:
                current["special_sources"].append(fut.result())
            except Exception as e:
                errors.append(f"special source failed: {e}")

    # Craft launcher catalog
    cc = manifest.get("craft_catalog", {})
    catalog_apps: list[dict[str, Any]] = []
    if cc.get("url"):
        try:
            raw_toml = client.request(cc["url"], raw=True, timeout=10)
            doc = tomllib.loads(raw_toml)
            catalog_apps = doc.get("apps", [])
        except Exception as e:
            fallback = cc.get("fallback_url")
            if fallback:
                try:
                    raw_toml = client.request(fallback, raw=True, timeout=20)
                    doc = tomllib.loads(raw_toml)
                    catalog_apps = doc.get("apps", [])
                    current["catalog_fallback_used"] = fallback
                    log(f"launcher catalog fetched via fallback {fallback}")
                except Exception as e2:
                    current["catalog_error"] = f"{e}; fallback failed: {e2}"
                    errors.append(f"launcher catalog fetch failed: {current['catalog_error']}")
            else:
                current["catalog_error"] = str(e)
                errors.append(f"launcher catalog fetch failed: {e}")

    catalog_repos: dict[str, dict[str, Any]] = {}
    for a in catalog_apps:
        if a.get("repo"):
            catalog_repos[a["repo"]] = a
    for extra in cc.get("extra_repos", []):
        catalog_repos.setdefault(extra, {"id": extra.split("/")[-1], "repo": extra, "kind": "launcher"})

    # Port coverage from homepage + artcraft-android ports/patches dirs + standalone repos
    homepage_apps = read_homepage_apps(root / "assets" / "apps.js")
    try:
        art_ports = gh_dir_names(client, "tzhazuma/artcraft-android", "ports")
        art_patches = gh_dir_names(client, "tzhazuma/artcraft-android", "patches")
    except Exception as e:
        art_ports, art_patches = [], []
        errors.append(f"artcraft port dir listing failed: {e}")

    port_ids: set[str] = set(homepage_apps.keys())
    for d in art_ports + art_patches:
        if d.endswith("-android"):
            port_ids.add(d[:-len("-android")])
        port_ids.add(d)
    # Repo metadata fetch for all catalog + extra repos in parallel
    repo_specs: dict[str, dict[str, Any]] = {}
    for r in catalog_repos:
        repo_specs[r] = {
            "repo": r, "branches": None, "release": True,
            "cargo_paths": ["apps/artcraft-launcher/Cargo.toml", "Cargo.toml"] if "craft-launcher" in r else ["Cargo.toml"],
        }
    repo_data: dict[str, dict[str, Any]] = {}
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        fmap = {ex.submit(fetch_github_upstream, client, sp): r for r, sp in repo_specs.items()}
        for fut in cf.as_completed(fmap):
            r = fmap[fut]
            try:
                repo_data[r] = fut.result()
            except Exception as e:
                errors.append(f"catalog repo {r} fetch failed: {e}")

    aliases = cc.get("alias_to_port_ids", {})
    standalone = cc.get("standalone_port_repos", {})
    catalog_rows = []
    for a in catalog_apps:
        cid = a.get("id", "")
        repo = a.get("repo", "")
        d = repo_data.get(repo, {})
        b0 = d.get("default_branch") or "main"
        head = (d.get("branches") or {}).get(b0, {})
        # Map catalog id to coverage
        candidates = {norm_id(cid)} | {norm_id(x) for x in aliases.get(cid, [])}
        matched_port_ids = [pid for pid in sorted(port_ids) if norm_id(pid) in candidates]
        where: list[str] = []
        if cid in homepage_apps:
            where.append("homepage/apps.js")
        for dname in art_ports:
            if any(norm_id(dname[:-len("-android")]) == norm_id(m) for m in ([cid] + aliases.get(cid, []))):
                where.append(f"ports/{dname}")
                break
        for dname in art_patches:
            if dname.endswith("-android") and any(norm_id(dname[:-len("-android")]) == norm_id(m) for m in ([cid] + aliases.get(cid, []))):
                where.append(f"patches/{dname}")
                break
        for sid, srepo in standalone.items():
            norm_targets = {norm_id(sid)} | ({norm_id("artcraftlauncher")} if sid == "craft-launcher" else set())
            if norm_id(cid) in norm_targets or (cid == "craft-launcher" and sid == "craft-launcher"):
                where.append(srepo)
        note = ""
        if cid == "pdfcraft":
            note = "上游仓库名为 pdfcraft，套件展示名为 PrintCraft"
        elif cid == "mailcraft":
            note = "上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft）"
        elif a.get("kind") == "community":
            note = "社区应用（来源见上游 repo 与 catalog）"
        catalog_rows.append({
            "id": cid,
            "name": a.get("name") or cid,
            "repo": repo,
            "kind": a.get("kind"),
            "bundle": a.get("bundle"),
            "release_tag": (d.get("release") or {}).get("tag"),
            "cargo_version": d.get("cargo_version"),
            "default_branch": b0,
            "head_sha": head.get("sha"),
            "head_date": head.get("date"),
            "homepage_version": homepage_apps.get(cid, {}).get("version"),
            "homepage_release": homepage_apps.get(cid, {}).get("release"),
            "covered": bool(matched_port_ids or where),
            "port_ids_matched": matched_port_ids,
            "where": where,
            "note": note,
        })
    for extra in cc.get("extra_repos", []):
        d = repo_data.get(extra, {})
        b0 = d.get("default_branch") or "main"
        head = (d.get("branches") or {}).get(b0, {})
        catalog_rows.append({
            "id": extra.split("/")[-1], "name": "ArtCraft Launcher (上游主仓库)", "repo": extra,
            "kind": "launcher", "bundle": None,
            "release_tag": (d.get("release") or {}).get("tag"),
            "cargo_version": d.get("cargo_version"),
            "default_branch": b0, "head_sha": head.get("sha"), "head_date": head.get("date"),
            "homepage_version": homepage_apps.get("artcraftlauncher", {}).get("version"),
            "homepage_release": homepage_apps.get("artcraftlauncher", {}).get("release"),
            "covered": True,
            "port_ids_matched": ["artcraftlauncher"],
            "where": ["artcraft-android launcher port", "craft-launcher-android standalone"],
            "note": "套件启动器本体（catalog 之外单独跟踪）",
        })
    current["craft_catalog"] = catalog_rows

    # Forks: explicit extra + dynamic forks owned by tzhazuma of tracked upstream repos
    fork_specs: dict[tuple[str, str, str], dict[str, str]] = {}
    for f in manifest.get("extra_forks_to_track", []):
        fork_specs[(f["fork"], f["upstream"], f["branch"])] = dict(f)

    tracked_up_repo_names: set[str] = set()
    for e in manifest.get("port_upstreams", []):
        for u in e.get("upstreams", []):
            tracked_up_repo_names.add(u["repo"].split("/")[-1])
    for r in catalog_repos:
        tracked_up_repo_names.add(r.split("/")[-1])
    # Also explicit known names that differ from upstream basename mapping
    known_basenames = sorted(tracked_up_repo_names | {
        "brew", "FreeCAD", "craft-launcher", "gridcraft", "termux-packages", "termux-tools",
        "deepseek-harness", "photocraft", "filmcraft", "lightcraft", "effectcraft", "vectorcraft",
        "figcraft", "designcraft", "deckcraft", "soundcraft", "cadcraft", "wordcraft", "pdfcraft",
    })

    def discover_fork(name: str):
        try:
            d = client.gh(f"/repos/tzhazuma/{name}", allow_404=True)
        except Exception:
            return None
        if not d or not d.get("fork") or not d.get("parent"):
            return None
        up_full = d["parent"]["full_name"]
        # Only forks related to our port/craft/homebrew/termux/logisim/blender/code-server ecosystems
        up_owner = up_full.split("/")[0].lower()
        if up_owner not in ("storytold", "homebrew", "termux", "freecad", "deepseek-ai",
                            "tangency-labs", "ucslabs", "uc-care-group", "logisim-evolution",
                            "coder", "blender", "alientechsoftware"):
            return None
        b = d["parent"].get("default_branch") or d.get("default_branch") or "main"
        return {"fork": f"tzhazuma/{name}", "upstream": up_full, "branch": b}

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for fut in cf.as_completed([ex.submit(discover_fork, n) for n in known_basenames]):
            try:
                r = fut.result()
                if r:
                    fork_specs[(r["fork"], r["upstream"], r["branch"])] = r
            except Exception:
                pass

    forks_list = list(fork_specs.values())
    forks_out: list[dict[str, Any]] = []
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        fmap = {
            ex.submit(compare_fork, client, f["fork"], f["upstream"], f["branch"]): f
            for f in forks_list
        }
        for fut in cf.as_completed(fmap):
            try:
                row = fut.result()
                row["sync_result"] = None
                forks_out.append(row)
            except Exception as e:
                f = fmap[fut]
                forks_out.append({**f, "error": str(e), "sync_result": None})

    if sync_forks:
        def do_sync(row):
            if row.get("ahead_by") == 0 and (row.get("behind_by") or 0) > 0:
                try:
                    res = client.gh(
                        f"/repos/{row['fork']}/merge-upstream", method="POST",
                        payload={"branch": row["branch"]}, allow_404=True, sync=True,
                    )
                    row["sync_result"] = f"merged: {res.get('merge_type') if res else 'unknown'}" if res else "not found"
                except Exception as e:
                    row["sync_result"] = f"failed: {str(e)[:160]}"
            elif (row.get("ahead_by") or 0) > 0:
                row["sync_result"] = "skipped: has local commits (never force-push)"
            return row
        with cf.ThreadPoolExecutor(max_workers=4) as ex:
            forks_out = list(ex.map(do_sync, forks_out))

    current["forks"] = sorted(forks_out, key=lambda r: r.get("fork", ""))
    current["port_upstreams"] = sorted(current["port_upstreams"], key=lambda r: (r["port_repo"], r["repo"]))
    current["special_sources"] = sorted(current["special_sources"], key=lambda r: r["id"])
    return current, errors


def snapshot_entries(cur: dict[str, Any]) -> dict[str, Any]:
    entries: dict[str, Any] = {}
    seen: dict[tuple[str, str], bool] = {}
    for row in cur["port_upstreams"]:
        pr = row["port_repo"]
        repo = row["repo"]
        for b, info in (row.get("branches") or {}).items():
            k = f"branch:{pr}->{repo}:{b}"
            entries[k] = {"sha": info.get("sha"), "date": info.get("date"), "message": info.get("message")}
        if row.get("release"):
            k = f"release:{pr}->{repo}"
            entries[k] = {"tag": row["release"].get("tag"), "published_at": row["release"].get("published_at")}
        if row.get("cargo_version"):
            k = f"cargo:{pr}->{repo}"
            entries[k] = {"version": row["cargo_version"]}
        if row.get("pin_delta"):
            entries[f"pindelta:{pr}->{repo}"] = row["pin_delta"]
        for tag in row.get("tags", [])[:1]:
            entries[f"top-tag:{pr}->{repo}"] = {"tag": tag}
        for err in row.get("errors", []):
            seen[(pr, err)] = True
    for sp in cur["special_sources"]:
        if sp["type"] == "gnu_ftp":
            entries["special:gnu_octave"] = {"version": sp.get("latest_version")}
        elif sp["type"] == "npm":
            entries[f"special:npm:{sp['package']}"] = {"version": sp.get("version"), "integrity": sp.get("integrity")}
    for row in cur["craft_catalog"]:
        if row["id"] == "craft-launcher" and row["kind"] == "launcher":
            continue
        entries[f"catalog:{row['id']}"] = {
            "repo": row["repo"], "release_tag": row.get("release_tag"),
            "cargo_version": row.get("cargo_version"), "head_sha": row.get("head_sha"),
        }
    return entries


def diff_entries(old_entries: dict[str, Any], new_entries: dict[str, Any]) -> list[str]:
    changes: list[str] = []
    for k in sorted(new_entries):
        old = old_entries.get(k)
        new = new_entries[k]
        if old == new:
            continue
        label = k
        if old is None:
            changes.append(f"新增跟踪 `{label}`：{json.dumps(new, ensure_ascii=False)[:160]}")
            continue
        if k.startswith("branch:"):
            if old.get("sha") != new.get("sha"):
                changes.append(f"`{label}` 分支 HEAD 移动：`{str(old.get('sha'))[:10]}` → `{str(new.get('sha'))[:10]}`（{str(old.get('date'))[:10]} → {str(new.get('date'))[:10]}）{new.get('message','')}")
        elif k.startswith("release:"):
            if old.get("tag") != new.get("tag"):
                changes.append(f"🚀 `{label}` 上游 Release：`{old.get('tag')}` → `{new.get('tag')}`（{str(new.get('published_at'))[:10]}）")
        elif k.startswith("cargo:"):
            changes.append(f"📦 `{label}` Cargo 版本：`{old.get('version')}` → `{new.get('version')}`")
        elif k.startswith("special:"):
            changes.append(f"📦 `{label}` 版本：`{old.get('version')}` → `{new.get('version')}`")
        elif k.startswith("catalog:"):
            diffs = []
            if old.get("release_tag") != new.get("release_tag"):
                diffs.append(f"Release `{old.get('release_tag')}` → `{new.get('release_tag')}`")
            if old.get("cargo_version") != new.get("cargo_version"):
                diffs.append(f"Cargo `{old.get('cargo_version')}` → `{new.get('cargo_version')}`")
            if old.get("repo") != new.get("repo"):
                diffs.append(f"仓库迁移 `{old.get('repo')}` → `{new.get('repo')}`")
            if old.get("head_sha") != new.get("head_sha"):
                diffs.append(f"HEAD `{str(old.get('head_sha'))[:8]}` → `{str(new.get('head_sha'))[:8]}`")
            if diffs:
                icon = "🚀" if (old.get("release_tag") != new.get("release_tag") or old.get("cargo_version") != new.get("cargo_version") or old.get("repo") != new.get("repo")) else "•"
                changes.append(f"{icon} `{label}`：{'，'.join(diffs)}")
        else:
            changes.append(f"`{label}` 变化")
    return changes


def render_report(cur: dict[str, Any], changes: list[str], first_run: bool, errors: list[str]) -> str:
    lines = [
        "# 上游跟踪报告",
        "",
        f"- 检查时间（UTC）：`{cur['checked_at']}`",
        f"- 状态模式：{'首次建立基线（后续仅报告增量变化）' if first_run else '与上次已提交状态对比'}",
        f"- 本次检测到的上游增量变化数：**{len(changes)}**",
        f"- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**{sum(1 for r in cur['craft_catalog'] if not r['covered'])}**",
        "",
        "## 1. 本次增量变化",
        "",
    ]
    if changes:
        lines += [f"- {c}" for c in changes[:200]]
        if len(changes) > 200:
            lines.append(f"- ……其余 {len(changes) - 200} 条略（见 `.upstream-state.json`）")
    else:
        lines.append("自上次跟踪以来无新增变化（或首次建立基线）。")

    lines += [
        "",
        "## 2. 各移植仓库对应的上游状态",
        "",
        "| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |",
        "|---|---|---|---|---|---|",
    ]
    for r in cur["port_upstreams"]:
        brs = "<br>".join(
            f"`{b}`: `{str(v.get('sha'))[:8]}` ({str(v.get('date'))[:10]})"
            for b, v in (r.get("branches") or {}).items()
        )
        rel = (r.get("release") or {}).get("tag") or "—"
        tags = f" / 最新 tag: `{r['tags'][0]}`" if r.get("tags") else ""
        extra_note = ""
        if r.get("pin_delta") and r["pin_delta"].get("commits_since_pin") is not None:
            extra_note = f" 距行为参考提交 `+{r['pin_delta']['commits_since_pin']}` 个上游提交。"
        lines.append(
            f"| `{r['port_repo']}` | `{r['repo']}` | {brs}{tags} | `{rel}` | `{r.get('cargo_version') or '—'}` | {r.get('port_notes', '')}{extra_note} |"
        )

    lines += [
        "",
        "## 3. 特殊来源（GNU FTP / npm）",
        "",
        "| 来源 | 当前版本 | 附加信息 |",
        "|---|---|---|",
    ]
    for sp in cur["special_sources"]:
        if sp["type"] == "gnu_ftp":
            lines.append(f"| GNU Octave FTP | `{sp.get('latest_version')}` | 近期：{', '.join(sp.get('recent_versions', []))} |")
        elif sp["type"] == "npm":
            lines.append(f"| npm `{sp['package']}` | `{sp.get('version')}` | integrity `{sp.get('integrity')}` |")

    lines += [
        "",
        "## 4. ArtCraft 官方在线目录覆盖检查（`launcher-catalog.toml`）",
        "",
        "未出现在主页/移植目录中的应用标记为 **未移植（新候选）**。仅做跟踪与报告，不自动宣称已移植。",
        "",
        "| ID | 上游仓库 | 类型 | 上游 Release | Cargo 版本 | 主页版本 | Android 移植覆盖 | 备注 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    unported: list[str] = []
    for r in cur["craft_catalog"]:
        cov = ("✅ " + ", ".join(r["where"][:3])) if r["covered"] else "❌ **未移植（新候选）**"
        if not r["covered"]:
            unported.append(f"`{r['id']}` ({r['repo']}, release `{r.get('release_tag')}`)")
        lines.append(
            f"| `{r['id']}` | `{r['repo']}` | {r['kind']} | `{r.get('release_tag') or '—'}` | "
            f"`{r.get('cargo_version') or '—'}` | `{r.get('homepage_version') or '—'}` | {cov} | {r['note']} |"
        )
    lines += [
        "",
        f"**未移植候选（{len(unported)}）**：" + ("、".join(unported) if unported else "无（目录内应用均已有对应移植目录）"),
    ]

    lines += [
        "",
        "## 5. tzhazuma 相关 fork 同步状态",
        "",
        "`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。",
        "",
        "| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |",
        "|---|---|---|---|---|---|",
    ]
    for f in cur["forks"]:
        if "error" in f:
            lines.append(f"| `{f['fork']}` | `{f['upstream']}` | ? | ? | 读取失败 | {f['error'][:100]} |")
        else:
            st = "✅ 已同步" if f["behind_by"] == 0 else ("分叉" if f["ahead_by"] else "落后")
            lines.append(
                f"| `{f['fork']}` | `{f['upstream']}` | {f['ahead_by']} | {f['behind_by']} | {st} | {f.get('sync_result') or '—'} |"
            )

    if errors:
        lines += ["", "## 6. 本次抓取警告（未阻塞整体流程）", ""]
        lines += [f"- `{e[:200]}`" for e in errors[:30]]
    lines.append("")
    return "\n".join(lines)


def update_issue(client: Client, repo: str, report: str) -> str:
    try:
        client.gh(f"/repos/{repo}/labels", method="POST",
                  payload={"name": ISSUE_LABEL, "color": "0e8a16", "description": "Upstream tracking"})
    except Exception:
        pass  # label already exists
    issues = client.gh(
        f"/repos/{repo}/issues?state=open&labels={ISSUE_LABEL}&per_page=20", allow_404=True,
    ) or []
    existing = next((i for i in issues if "pull_request" not in i and i.get("title") == ISSUE_TITLE), None)
    body = report if len(report) < 64000 else report[:63900] + "\n\n_(truncated)_\n"
    if existing:
        r = client.gh(f"/repos/{repo}/issues/{existing['number']}", method="PATCH",
                      payload={"body": body, "title": ISSUE_TITLE})
        return f"updated issue #{existing['number']}: {r.get('html_url')}"
    r = client.gh(f"/repos/{repo}/issues", method="POST",
                  payload={"title": ISSUE_TITLE, "body": body, "labels": [ISSUE_LABEL]})
    return f"created issue #{r.get('number')}: {r.get('html_url')}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    here = pathlib.Path(__file__).resolve().parent.parent
    ap.add_argument("--manifest", default=str(here / "upstream-manifest.json"))
    ap.add_argument("--state", default=str(here / ".upstream-state.json"))
    ap.add_argument("--report", default=str(here / "upstream-report.md"))
    ap.add_argument("--root", default=str(here))
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "tzhazuma/android-ports"))
    ap.add_argument("--token", default=None)
    ap.add_argument("--sync-token", default=None)
    ap.add_argument("--sync-forks", action="store_true",
                    help="Attempt merge-upstream for pure forks (ahead_by=0). Needs token with access to those repos.")
    ap.add_argument("--open-issue", action="store_true")
    ap.add_argument("--fail-on-changes", action="store_true")
    args = ap.parse_args()

    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    token = resolve_token(args.token)
    client = Client(token, args.sync_token)

    state_path = pathlib.Path(args.state)
    old_state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    old_entries = old_state.get("entries", {})
    first_run = not bool(old_entries)

    log(f"Checking upstreams (token={'set' if token else 'UNAUTHENTICATED'}) ...")
    cur, errors = collect_all(client, manifest, pathlib.Path(args.root), sync_forks=args.sync_forks)
    new_entries = snapshot_entries(cur)

    # Preserve previous values for entries that failed to refresh this run so transient
    # network errors never masquerade as an upstream change next run.
    merged_entries = dict(old_entries)
    for k, v in new_entries.items():
        if v is not None and isinstance(v, dict) and isinstance(old_entries.get(k), dict):
            prev = old_entries[k]
            v = {fk: (fv if fv is not None else prev.get(fk)) for fk, fv in v.items()}
        if v is not None:
            merged_entries[k] = v
            new_entries[k] = v

    changes = [] if first_run else diff_entries(old_entries, new_entries)
    report = render_report(cur, changes, first_run, errors)
    state_path.write_text(json.dumps({"entries": merged_entries}, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    pathlib.Path(args.report).write_text(report, encoding="utf-8")
    print(report)

    if args.open_issue:
        try:
            info = update_issue(client, args.repo, report)
            log(info)
        except Exception as e:
            log(f"issue update failed (non-fatal): {e}")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as f:
            f.write(report)

    if args.fail_on_changes and changes:
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
