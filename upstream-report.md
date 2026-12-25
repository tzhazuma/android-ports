# 上游跟踪报告

- 检查时间（UTC）：`2026-12-25T09:47:47.748310+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**12**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`0edac2d461` → `e1cb15fa13`（2026-12-25 → 2026-12-25）Merge pull request #334842 from Homebrew/dependabot/github_actions/github-actions-db941f51ae
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`342bc8233b` → `5802e62f09`（2026-12-25 → 2026-12-25）Merge pull request #1218 from AlienTechSoftware/nightly/release-v0.0.43
- 📦 `cargo:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` Cargo 版本：`0.0.42` → `0.0.43`
- • `catalog:boxcraft`：HEAD `27c5aa3e` → `e3b3b4ea`
- • `catalog:cadcraft`：HEAD `e07df72c` → `2d4091e7`
- 🚀 `catalog:deckcraft`：Release `v0.20.0` → `None`
- • `catalog:lightcraft`：HEAD `e4fd96f3` → `75eb6237`
- 🚀 `catalog:notecraft`：Cargo `0.0.42` → `0.0.43`，HEAD `342bc823` → `5802e62f`
- • `catalog:solidcraft`：HEAD `df689479` → `29ae86b1`
- • `catalog:soundcraft`：HEAD `82866f22` → `17b20161`
- • `catalog:vectorcraft`：HEAD `82c311bf` → `0b96571f`
- 🚀 `catalog:wordcraft`：Release `v0.22.0` → `None`，Cargo `0.22.0` → `None`，HEAD `2ae361dd` → `None`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `8a049801` (2026-12-24) | `v0.21.2` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `8a049801` (2026-12-24) | `v0.21.2` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `5087d6fa` (2026-12-24) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `8a049801` (2026-12-24) | `v0.21.2` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `e018ed8b` (2026-12-23) / 最新 tag: `dsh-v0.4.0-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `f1fb3059` (2026-12-24) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `88c5a8e3` (2026-12-24) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `16c9ade6` (2026-12-25) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `e1cb15fa` (2026-12-25) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `fc54c7ea` (2026-12-24) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+26` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `5802e62f` (2026-12-25) | `v0.0.42` | `0.0.43` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `f4e69f82` (2026-12-24) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `4ec0a26f` (2026-12-25) | `—` | `—` |  |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-tools` | `master`: `2fae61db` (2026-12-22) | `—` | `—` |  |
| `tzhazuma/vscode-android` | `coder/code-server` | `main`: `75186620` (2026-12-19) | `v4.151.0` | `—` |  |

## 3. 特殊来源（GNU FTP / npm）

| 来源 | 当前版本 | 附加信息 |
|---|---|---|
| GNU Octave FTP | `11.3.0` | 近期：10.2.0, 10.3.0, 11.1.0, 11.2.0, 11.3.0 |
| npm `@deepseek-ai/dsh` | `0.3.0-rc.4` | integrity `sha512-oFCpk2UMNSwwVECCq7HIbOD7zwg7z9CXkaDKXhUd00AdsE7fG6WFd4P32AN+qmO+uwvloK5QqHMReu1823p37Q==` |

## 4. ArtCraft 官方在线目录覆盖检查（`launcher-catalog.toml`）

未出现在主页/移植目录中的应用标记为 **未移植（新候选）**。仅做跟踪与报告，不自动宣称已移植。

| ID | 上游仓库 | 类型 | 上游 Release | Cargo 版本 | 主页版本 | Android 移植覆盖 | 备注 |
|---|---|---|---|---|---|---|---|
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.24.6` | `—` | ✅ patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `—` | ✅ ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `—` | ✅ patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `—` | ✅ patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `—` | ✅ patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `—` | ✅ ports/anicraft-android |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `—` | ✅ ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `—` | ✅ ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `—` | `—` | `—` | ✅ ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `—` | ✅ ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `—` | `0.20.0` | `—` | ✅ ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `—` | ✅ ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `—` | ✅ ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `—` | ✅ ports/texturecraft-android |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `—` | ✅ ports/materialcraft-android |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.8.0` | `—` | ✅ ports/craft-anything-android |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.1` | `0.1.1` | `—` | ✅ ports/stencilcraft-android |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `—` | ✅ ports/loopcraft-android |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `—` | ✅ ports/boxcraft-android |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.72.0` | `0.72.0` | `—` | ✅ ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.19.0` | `—` | ✅ ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.43` | `—` | ✅ tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.2` | `0.21.3` | `—` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 7 | 4 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 197 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 11 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 8 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 109 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 11 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 600 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 551 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 14 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 1726 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 0 | ✅ 已同步 | — |

## 6. 本次抓取警告（未阻塞整体流程）

- `catalog repo storytold/wordcraft fetch failed: HTTP 0 GET https://api.github.com/repos/storytold/wordcraft: `
