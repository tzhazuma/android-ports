# 上游跟踪报告

- 检查时间（UTC）：`2027-01-01T01:38:52.650586+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**31**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`78513ba5aa` → `bfa84a3f6a`（2026-12-31 → 2026-12-31）Merge pull request #2235 from storytold/feat/craft-controls
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`78513ba5aa` → `bfa84a3f6a`（2026-12-31 → 2026-12-31）Merge pull request #2235 from storytold/feat/craft-controls
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`415c50dc48` → `0b1a7e06ba`（2026-12-31 → 2026-12-31）Refactor: Port some compositor shaders into BSL
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`78513ba5aa` → `bfa84a3f6a`（2026-12-31 → 2026-12-31）Merge pull request #2235 from storytold/feat/craft-controls
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`8ab45fedaa` → `1a873a4062`（2026-12-31 → 2026-12-31）CMake: Fix Matplotlib detection when the package is missing
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`5b4f12c124` → `d57f5d5040`（2026-12-30 → 2026-12-31）Merge pull request #5982 from dylanmtaylor/feat/shared-craft-controls
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`11ce0c0669` → `5ca2793db5`（2026-12-31 → 2026-12-31）Merge pull request #25286 from Homebrew/portable-ruby-arm-github-runner
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`4c7ec40ef8` → `dcd6b9c1f7`（2026-12-31 → 2027-01-01）Merge pull request #336004 from Homebrew/qtwebengine-libglvnd
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`d7eb160439` → `a085b4133e`（2026-12-31 → 2026-12-31）fix(ui): keep formatting when pasting with the keyboard (#1344)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`744693f0c0` → `1c6c799180`（2026-12-30 → 2026-12-28）sort, issorted: Accept "ComparisonMethod", "MissingPlacement", and DIM.
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`5305278b17` → `0acfaa796c`（2026-12-31 → 2027-01-01）bump(x11/plank-reloaded): 0.11.180
- • `catalog:anicraft`：HEAD `f61d51f8` → `d13d4728`
- • `catalog:cadcraft`：HEAD `aaa08430` → `24bb8448`
- 🚀 `catalog:craft-anything`：Release `v0.7.0` → `v0.8.0`，HEAD `2311716f` → `496d42c7`
- • `catalog:deckcraft`：HEAD `4771b483` → `cc48f797`
- • `catalog:designcraft`：HEAD `77ff1b41` → `f141dd47`
- • `catalog:effectcraft`：HEAD `41106262` → `f04a5c40`
- • `catalog:figcraft`：HEAD `64346935` → `ef4bc8ec`
- • `catalog:filmcraft`：HEAD `fe83bcea` → `cd4a2fbd`
- • `catalog:gridcraft`：HEAD `5b4f12c1` → `d57f5d50`
- • `catalog:lightcraft`：HEAD `5e69695d` → `16f8634f`
- • `catalog:loopcraft`：HEAD `01a15860` → `bd367692`
- • `catalog:mailcraft`：HEAD `0996fb41` → `ad7fc4f0`
- 🚀 `catalog:notecraft`：Release `v0.0.45` → `v0.0.46`，HEAD `d7eb1604` → `a085b413`
- • `catalog:photocraft`：HEAD `bd86784f` → `d3357753`
- 🚀 `catalog:solidcraft`：Release `v0.78.0` → `v0.79.0`，Cargo `0.78.0` → `0.79.0`，HEAD `853e5ac2` → `00b39ba4`
- • `catalog:soundcraft`：HEAD `584a91dd` → `9d2f0958`
- • `catalog:texturecraft`：HEAD `b9d93a47` → `f686eb02`
- 🚀 `catalog:vectorcraft`：Cargo `0.25.3` → `0.28.0-dev`，HEAD `31890908` → `ca1cf912`
- • `catalog:wordcraft`：HEAD `698928a4` → `d4c90251`
- 🚀 `release:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` 上游 Release：`v0.0.45` → `v0.0.46`（2026-12-31）

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `bfa84a3f` (2026-12-31) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `bfa84a3f` (2026-12-31) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `0b1a7e06` (2026-12-31) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `bfa84a3f` (2026-12-31) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `c66d0951` (2026-12-29) / 最新 tag: `dsh-v0.4.1-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `1a873a40` (2026-12-31) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `d57f5d50` (2026-12-31) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `5ca2793d` (2026-12-31) | `7.0.25` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `dcd6b9c1` (2027-01-01) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `00976840` (2026-12-29) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+51` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `a085b413` (2026-12-31) | `v0.0.46` | `0.0.46` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `1c6c7991` (2026-12-28) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `0acfaa79` (2027-01-01) | `—` | `—` |  |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-tools` | `master`: `2fae61db` (2026-12-22) | `—` | `—` |  |
| `tzhazuma/vscode-android` | `coder/code-server` | `main`: `75186620` (2026-12-19) | `v4.151.0` | `—` |  |

## 3. 特殊来源（GNU FTP / npm）

| 来源 | 当前版本 | 附加信息 |
|---|---|---|
| GNU Octave FTP | `11.3.0` | 近期：10.2.0, 10.3.0, 11.1.0, 11.2.0, 11.3.0 |
| npm `@deepseek-ai/dsh` | `0.4.0-rc.2` | integrity `sha512-n5YMXGD3N7V6EtogLmrHo7zGZvLMU6NbLnDn5yFBEaZAyGocSGbWIiLa/Yr0mksP9BAbniGJtEMszHIwIQPNyg==` |

## 4. ArtCraft 官方在线目录覆盖检查（`launcher-catalog.toml`）

未出现在主页/移植目录中的应用标记为 **未移植（新候选）**。仅做跟踪与报告，不自动宣称已移植。

| ID | 上游仓库 | 类型 | 上游 Release | Cargo 版本 | 主页版本 | Android 移植覆盖 | 备注 |
|---|---|---|---|---|---|---|---|
| `photocraft` | `storytold/photocraft` | official | `v0.25.0` | `0.26.0` | `0.24.6` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.28.0-dev` | `0.27.0` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.24.0` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.27.0` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.4.0` | `0.4.1` | `0.3.0` | ✅ homepage/apps.js, ports/anicraft-android |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `v0.22.0` | `0.22.0` | `0.21.0` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.21.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.22.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `0.7.4` | ✅ homepage/apps.js, ports/texturecraft-android |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `0.5.0` | ✅ homepage/apps.js, ports/materialcraft-android |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.8.0` | `0.8.0` | `0.7.0` | ✅ homepage/apps.js, ports/craft-anything-android |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.1` | `0.1.2` | `0.1.1` | ✅ homepage/apps.js, ports/stencilcraft-android |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/loopcraft-android |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `0.1.0` | ✅ homepage/apps.js, ports/boxcraft-android |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.79.0` | `0.79.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.46` | `0.0.46` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 10 | 0 | ✅ 已同步 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 0 | ✅ 已同步 | — |
