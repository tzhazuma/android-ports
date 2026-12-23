#!/usr/bin/env python3
"""Serial cloud re-signer: apply Mac debug.keystore to published APK release assets (no build).

Runs inside GitHub Actions with GH_TOKEN / RESIGN_TOKEN having repo access. Idempotent: skips
assets already signed by certificate sha256 9c0dbe75... . Restores deleted suite assets from
suite-* workflow artifacts when available. Updates SHA256SUMS.txt once per touched release.
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import time

CERT = "9c0dbe75bdd9397ed171b8562105d9d51e814753ef9b488634cf0fb60524f066"
KS = "/tmp/mac.keystore"

ENV = dict(os.environ)
tok = os.environ.get("RESIGN_TOKEN") or os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
if tok:
    ENV["GH_TOKEN"] = tok
    ENV["GITHUB_TOKEN"] = tok


def sh(cmd, check=False):
    return subprocess.run([str(c) for c in cmd], env=ENV, capture_output=True, text=True, check=check)


def api(path):
    for i in range(5):
        p = sh(["gh", "api", path])
        if p.returncode == 0 and p.stdout.strip():
            try:
                return json.loads(p.stdout)
            except Exception:
                pass
        time.sleep(2)
    raise RuntimeError(f"api failed {path}")


def certs_sha(apk):
    p = sh([os.environ["APKSIGNER"], "verify", "--print-certs", str(apk)])
    s = (p.stdout + p.stderr).lower().replace(":", "").replace(" ", "")
    return CERT in s


def rebuild_sums(repo, tag):
    rel = api(f"repos/{repo}/releases/tags/{tag}")
    lines = []
    for a in sorted(rel.get("assets", []), key=lambda x: x["name"]):
        nm = a["name"]
        if nm == "SHA256SUMS.txt":
            continue
        dig = (a.get("digest") or "").replace("sha256:", "").strip()
        if len(dig) == 64:
            lines.append(f"{dig}  {nm}")
    d = tempfile.mkdtemp(prefix="sums-")
    p = pathlib.Path(d) / "SHA256SUMS.txt"
    p.write_text("\n".join(lines) + ("\n" if lines else ""))
    ok = False
    for _ in range(4):
        r = sh(["gh", "release", "upload", tag, "-R", repo, str(p), "--clobber"])
        if r.returncode == 0:
            ok = True
            break
        time.sleep(3)
    shutil.rmtree(d, ignore_errors=True)
    return ok


def find_apk_from_artifacts(repo, name_filters, target_name):
    """Download candidate non-expired artifacts newest-first until one contains a .apk."""
    import zipfile
    art_list = api(f"repos/{repo}/actions/artifacts?per_page=100")
    cands = []
    for a in art_list.get("artifacts", []):
        if a.get("expired"):
            continue
        an = a.get("name", "")
        if any(f in an for f in name_filters):
            cands.append(a)
    cands.sort(key=lambda a: a.get("created_at", ""), reverse=True)
    for a0 in cands[:15]:
        d = tempfile.mkdtemp(prefix="art-")
        zpath = pathlib.Path(d) / "a.zip"
        try:
            with open(zpath, "wb") as wf:
                p = subprocess.run(["gh", "api", f"repos/{repo}/actions/artifacts/{a0['id']}/zip"],
                                   env=ENV, stdout=wf, stderr=subprocess.PIPE, timeout=300)
            if p.returncode != 0 or not zipfile.is_zipfile(zpath):
                shutil.rmtree(d, ignore_errors=True)
                continue
            with zipfile.ZipFile(zpath) as zf:
                members = [n for n in zf.namelist() if n.endswith(".apk") and not n.endswith("/")]
                if not members:
                    shutil.rmtree(d, ignore_errors=True)
                    continue
                # prefer asset target name or largest apk
                members.sort(key=lambda n: (0 if pathlib.PurePosixPath(n).name == target_name else 1, -zf.getinfo(n).file_size))
                data = zf.read(members[0])
            keep = pathlib.Path(f"/tmp/src-{target_name}")
            keep.write_bytes(data)
            shutil.rmtree(d, ignore_errors=True)
            return keep
        except Exception:
            shutil.rmtree(d, ignore_errors=True)
            continue
    return None


def find_suite_apk_from_artifact(target_name):
    m = re.match(r"^(.+)-\d+\.\d+", target_name)
    if not m:
        return None
    stem = m.group(1)
    return find_apk_from_artifacts("tzhazuma/artcraft-android", [f"suite-{stem}", stem], target_name)


def process_asset(repo, tag, name, rel_assets):
    a = next((x for x in rel_assets if x["name"] == name), None)
    work = tempfile.mkdtemp(prefix="w-")
    try:
        src = None
        if a is not None:
            p = sh(["gh", "release", "download", tag, "-R", repo, "-p", name, "-D", work, "--clobber"])
            cand = pathlib.Path(work) / name
            if p.returncode == 0 and cand.exists():
                src = cand
        elif repo == "tzhazuma/artcraft-android" and tag == "v2026.12.22":
            src = find_suite_apk_from_artifact(name)
        elif repo == "tzhazuma/vscode-android":
            src = find_apk_from_artifacts(repo, ["VSCode-android-"], name)
        elif repo == "tzhazuma/dsh-android":
            src = find_apk_from_artifacts(repo, ["dsh"], name)
        if src is None or not pathlib.Path(src).exists():
            return f"RESULT status=MISSING_SOURCE repo={repo} tag={tag} name={name}"

        if certs_sha(src):
            cur_dig = ((a or {}).get("digest") or "").replace("sha256:", "")
            if a is not None and cur_dig and hashlib.sha256(pathlib.Path(src).read_bytes()).hexdigest() == cur_dig:
                return f"RESULT status=ALREADY_MAC repo={repo} tag={tag} name={name}"

        orig_copied = pathlib.Path(work) / "orig_copy.apk"
        shutil.copy2(src, orig_copied)
        aligned = pathlib.Path(work) / "aligned.apk"
        bt_dir = str(pathlib.Path(os.environ["APKSIGNER"]).parent)
        z16 = sh([f"{bt_dir}/zipalign", "-c", "-P", "16", "4", str(orig_copied)])
        if z16.returncode == 0:
            shutil.copy2(orig_copied, aligned)
        else:
            r16 = sh([f"{bt_dir}/zipalign", "-f", "-P", "16", "4", str(orig_copied), str(aligned)])
            if r16.returncode != 0 or sh([f"{bt_dir}/zipalign", "-c", "-P", "16", "4", str(aligned)]).returncode != 0:
                sh([f"{bt_dir}/zipalign", "-f", "4", str(orig_copied), str(aligned)], check=True)

        out_dir = pathlib.Path(work) / "out"
        out_dir.mkdir()
        out = out_dir / name
        sg = sh([os.environ["APKSIGNER"], "sign", "--ks", KS, "--ks-pass", "pass:android",
                 "--key-pass", "pass:android", "--v4-signing-enabled", "false",
                 "--out", str(out), str(aligned)])
        if sg.returncode != 0 or not out.exists():
            return f"RESULT status=SIGN_FAIL repo={repo} tag={tag} name={name} err={sg.stderr[-120:]!r}"
        if not certs_sha(out):
            return f"RESULT status=CERT_FAIL repo={repo} tag={tag} name={name}"

        ok_up = False
        for _ in range(3):
            up = sh(["gh", "release", "upload", tag, "-R", repo, str(out), "--clobber"])
            if up.returncode == 0:
                ok_up = True
                break
            time.sleep(4)
        if not ok_up:
            return f"RESULT status=UPLOAD_FAIL repo={repo} tag={tag} name={name}"

        local_sha = hashlib.sha256(out.read_bytes()).hexdigest()
        local_sz = out.stat().st_size
        rel2 = api(f"repos/{repo}/releases/tags/{tag}")
        a2 = next((x for x in rel2.get("assets", []) if x["name"] == name), None)
        dig2 = ((a2 or {}).get("digest") or "").replace("sha256:", "")
        dig_sz = (a2 or {}).get("size")
        matched = (dig2 == local_sha and dig_sz == local_sz)
        return f"RESULT status={'SIGNED_VERIFIED' if matched else 'DIGEST_RACE'} repo={repo} tag={tag} name={name} size={local_sz} sha256={local_sha[:16]}..."
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ks_sha = hashlib.sha256(pathlib.Path(KS).read_bytes()).hexdigest()
    assert ks_sha == "3d0ab5306cf6a7013aea22de105fc941230e1a544287c49fa88ab238f8a6962f", f"ks sha mismatch {ks_sha}"

    suite_repo, suite_tag = "tzhazuma/artcraft-android", "v2026.12.22"
    suite_rel = api(f"repos/{suite_repo}/releases/tags/{suite_tag}")
    targets = [(suite_repo, suite_tag, a["name"]) for a in suite_rel.get("assets", []) if a["name"].endswith(".apk")]
    # Also include expected suite APK names currently known (in case missing due earlier clobber)
    for extra in ["cadcraft-0.22.1-android-arm64.apk", "deckcraft-0.20.0-android-arm64.apk", "figcraft-0.21.0-android-arm64.apk",
                  "vectorcraft-0.27.0-android-arm64.apk", "photocraft-0.24.6-android-arm64.apk",
                  "pdfcraft-0.23.2-android-arm64.apk", "solidcraft-0.69.1-android-arm64.apk", "solidcraft-0.70.0-android-arm64.apk"]:
        if (suite_repo, suite_tag, extra) not in targets:
            targets.append((suite_repo, suite_tag, extra))

    targets += [
        ("tzhazuma/logisim-evolution-mobile", "v1.0.0-r2", "LogisimEvolution-1.0.0-android-arm64.apk"),
        ("tzhazuma/dsh-android", "v0.3.0-rc.4", "dsh-android-0.3.0-rc.4-arm64.apk"),
        ("tzhazuma/vscode-android", "v4.151.0-android", "VSCode-android-arm64.apk"),
        ("tzhazuma/gridcraft-android", "v0.20.0", "GridCraft-0.20.0-android-arm64.apk"),
        ("tzhazuma/notecraft-android", "v0.0.42", "notecraft-0.0.42-android-arm64.apk"),
        ("tzhazuma/craft-launcher-android", "v0.21.0", "ArtCraftLauncher-0.21.0-android-arm64.apk"),
    ]

    planned_releases = [
        ("tzhazuma/freecad-android", "v26.3-android", "FreeCAD-26.3-android-arm64.apk"),
        ("tzhazuma/blender-android", "v5.3.0-alpha-android-2ca6aa7b28", "blender-5.3.0-alpha-android-arm64-v8a.apk"),
        ("tzhazuma/octave-android", "v11.3.0-android", "Octave-11.3.0-android-arm64.apk"),
        ("tzhazuma/craft-launcher-android", "v0.21.1", "ArtCraftLauncher-0.21.1-android-arm64.apk"),
    ]
    extra_planned_results = []
    all_rel_targets = {(r, t) for r, t, _ in targets}
    for repo, tag, expected_name in planned_releases:
        if (repo, tag) in all_rel_targets:
            continue
        try:
            rel = api(f"repos/{repo}/releases/tags/{tag}")
        except Exception as e:
            extra_planned_results.append(f"RESULT status=RELEASE_NOT_YET repo={repo} tag={tag} err={str(e)[:80]!r}")
            continue
        all_rel_targets.add((repo, tag))
        names = [a["name"] for a in rel.get("assets", []) if a["name"].endswith(".apk")]
        if expected_name not in names:
            names.append(expected_name)
        for n in sorted(set(names)):
            targets.append((repo, tag, n))

    touched = {(r, t) for r, t, _ in targets}
    results = list(extra_planned_results)
    for repo, tag, name in targets:
        try:
            rel = api(f"repos/{repo}/releases/tags/{tag}")
            line = process_asset(repo, tag, name, rel.get("assets", []))
        except Exception as e:
            line = f"RESULT status=EXCEPTION repo={repo} tag={tag} name={name} err={str(e)[:160]!r}"
        results.append(line)
        print(line, flush=True)

    for repo, tag in sorted(touched):
        try:
            ok = rebuild_sums(repo, tag)
        except Exception as e:
            ok = False
            print(f"SUMS_ERROR repo={repo} tag={tag} err={str(e)[:120]!r}", flush=True)
        print(f"SUMS_RELEASE repo={repo} tag={tag} ok={ok}", flush=True)

    summary = "\n".join(results)
    with open(os.environ.get("GITHUB_STEP_SUMMARY", "/tmp/gh_summary.md"), "a") as f:
        f.write("## Mac debug re-sign results\n\n```text\n" + summary + "\n```\n")
    print(f"DONE processed={len(results)}", flush=True)


if __name__ == "__main__":
    main()
