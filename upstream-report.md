# 上游跟踪报告

- 检查时间（UTC）：`2026-12-22T18:23:32.750945+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**20**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**6**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`98f90b64b5` → `ea4824d2a3`（2026-12-22 → 2026-12-22）Merge pull request #2182 from Jeremy8776/fix/theme-text-colors
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`98f90b64b5` → `ea4824d2a3`（2026-12-22 → 2026-12-22）Merge pull request #2182 from Jeremy8776/fix/theme-text-colors
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`d812e05433` → `c424b0dabb`（2026-12-22 → 2026-12-22）Refactor: Mesh: Move edge calculation functions to separate header
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`98f90b64b5` → `ea4824d2a3`（2026-12-22 → 2026-12-22）Merge pull request #2182 from Jeremy8776/fix/theme-text-colors
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`b6c08185c5` → `9fa33dfcda`（2026-12-22 → 2026-12-22）Merge pull request #25105 from Homebrew/test-svn-remote-locally
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`92c37f24e0` → `21084155a3`（2026-12-22 → 2026-12-22）Merge pull request #334180 from Homebrew/bump-darkline-cli-1.5.2
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`54e9c1ff76` → `e4a843cde3`（2026-12-22 → 2026-12-22）fix(editor): keep link addresses whole when stars are protected (#1099)
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`235844d86f` → `aaeabc28ad`（2026-12-22 → 2026-12-22）bump(main/glab-cli): 1.141.0
- • `catalog:effectcraft`：HEAD `497566f8` → `e11ba281`
- • `catalog:figcraft`：HEAD `967c1d09` → `7c677922`
- • `catalog:loopcraft`：HEAD `9c64329d` → `7c926f24`
- • `catalog:materialcraft`：HEAD `6c107abd` → `07dde418`
- • `catalog:notecraft`：HEAD `54e9c1ff` → `e4a843cd`
- • `catalog:pdfcraft`：HEAD `e455e2ec` → `6747a652`
- • `catalog:photocraft`：HEAD `f304dd26` → `ada19dd9`
- • `catalog:solidcraft`：HEAD `dce7e9b5` → `849ca61b`
- • `catalog:soundcraft`：HEAD `92bc0cb5` → `f8c9e64d`
- • `catalog:texturecraft`：HEAD `3102cd13` → `a05b5548`
- • `catalog:vectorcraft`：HEAD `649f601a` → `17a11391`
- • `catalog:wordcraft`：HEAD `5243244b` → `db15f101`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `ea4824d2` (2026-12-22) | `v0.21.0` | `0.21.1` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `ea4824d2` (2026-12-22) | `v0.21.0` | `0.21.1` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `c424b0da` (2026-12-22) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `ea4824d2` (2026-12-22) | `v0.21.0` | `0.21.1` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `9e7a0955` (2026-12-17) / 最新 tag: `dsh-v0.3.0-rc.4` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `384dc893` (2026-12-22) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `9d1b49a5` (2026-12-22) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `9fa33dfc` (2026-12-22) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `21084155` (2026-12-22) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `a0e318ca` (2026-12-22) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+24` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `e4a843cd` (2026-12-22) | `v0.0.42` | `0.0.42` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `a03fc5bb` (2026-12-22) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `aaeabc28` (2026-12-22) | `—` | `—` |  |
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
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.24.6` | `0.15.1` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.24.2` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.27.0` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `—` | ❌ **未移植（新候选）** |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.22.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `—` | ❌ **未移植（新候选）** |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `—` | ❌ **未移植（新候选）** |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.7.0` | `—` | ❌ **未移植（新候选）** |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `—` | `0.1.0` | `—` | ❌ **未移植（新候选）** |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `—` | ❌ **未移植（新候选）** |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.69.1` | `0.69.0` | `0.45.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.18.0` | `0.19.0` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.42` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.0` | `0.21.1` | `0.21.0` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（6）**：`anicraft` (storytold/anicraft, release `v0.3.0`)、`texturecraft` (storytold/texturecraft, release `v0.7.4`)、`materialcraft` (storytold/materialcraft, release `v0.5.0`)、`craft-anything` (storytold/craft-anything, release `v0.7.0`)、`stencilcraft` (storytold/stencilcraft, release `None`)、`loopcraft` (storytold/loopcraft, release `None`)

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 1 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 3 | 6 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 35 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | ? | ? | 读取失败 | HTTP 0 GET https://api.github.com/repos/storytold/craft-launcher/compare/main...tzhazuma%3Acraft-lau |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 9 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 13 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 94 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 40 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 5 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 14 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 34 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 314 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 231 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 12 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 379 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 14 | 落后 | — |
