# 上游跟踪报告

- 检查时间（UTC）：`2026-12-29T01:40:36.723841+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**34**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`745bd19cbc` → `6f96177692`（2026-12-26 → 2026-12-29）docs: add ACCESSIBILITY.md (#1598)
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`745bd19cbc` → `6f96177692`（2026-12-26 → 2026-12-29）docs: add ACCESSIBILITY.md (#1598)
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`322b32c635` → `c02872fa9b`（2026-12-25 → 2026-12-28）Cycles: Make --cycles-device and tests use GPU for denoising
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`745bd19cbc` → `6f96177692`（2026-12-26 → 2026-12-29）docs: add ACCESSIBILITY.md (#1598)
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`11685958c0` → `24a8b598b0`（2026-12-28 → 2026-12-28）Draft: Continue SVG import after an ellipse with invalid radii (#35336)
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`e406936802` → `0b81913c10`（2026-12-27 → 2026-12-29）docs: add ACCESSIBILITY.md (#4711)
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`9fc2f51e72` → `c2f1faf317`（2026-12-28 → 2026-12-28）Merge pull request #25218 from Homebrew/std-swift-args-native-build
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`ec311ef416` → `ea5e247c74`（2026-12-28 → 2026-12-29）Merge pull request #334631 from Homebrew/bump-mgba-0.11.0
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`659b52372f` → `e16a1c503b`（2026-12-28 → 2026-12-28）fix(ui): wait for backup spinner in long-title test (#1297)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`c0d181ddc4` → `18477f28df`（2026-12-25 → 2026-12-23）var: Fix weighted variance of complex data.
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`f9b40b057a` → `9a442fff54`（2026-12-28 → 2026-12-28）bump(main/doxygen): 1.19.0
- • `catalog:anicraft`：HEAD `c7d3c76f` → `47df9f34`
- • `catalog:boxcraft`：HEAD `3821c193` → `941317cd`
- • `catalog:cadcraft`：HEAD `248b6acc` → `19d6ab42`
- • `catalog:craft-anything`：HEAD `cd7cd138` → `d0ac0fb1`
- • `catalog:deckcraft`：HEAD `d65eca65` → `b1698c3d`
- • `catalog:designcraft`：HEAD `266fe06b` → `91a30a86`
- • `catalog:effectcraft`：HEAD `b2af7065` → `1fd4d057`
- • `catalog:figcraft`：HEAD `97a4ddda` → `15d8d9f1`
- • `catalog:filmcraft`：HEAD `ac0624ea` → `d461c08c`
- • `catalog:gridcraft`：HEAD `e4069368` → `0b81913c`
- • `catalog:lightcraft`：HEAD `9bf53fd0` → `5265bb0b`
- • `catalog:loopcraft`：HEAD `5cde9edc` → `55fbb6e0`
- • `catalog:mailcraft`：HEAD `2333898c` → `9a957ff8`
- • `catalog:materialcraft`：HEAD `9b95218a` → `714b94df`
- • `catalog:notecraft`：HEAD `659b5237` → `e16a1c50`
- • `catalog:pdfcraft`：HEAD `f746ab59` → `11c63631`
- 🚀 `catalog:photocraft`：Cargo `0.24.6` → `0.26.0`，HEAD `85084a34` → `f28f42f9`
- 🚀 `catalog:solidcraft`：Release `v0.75.0` → `v0.76.0`，Cargo `0.75.0` → `0.76.0`，HEAD `c1b9f8c3` → `70714547`
- • `catalog:soundcraft`：HEAD `1fa40511` → `41133363`
- • `catalog:texturecraft`：HEAD `b7ce09a0` → `7ab6ff43`
- • `catalog:vectorcraft`：HEAD `0f9d0ee8` → `e3926874`
- • `catalog:wordcraft`：HEAD `8f27e9b2` → `71e02ef6`
- 🚀 `release:tzhazuma/homebrew-py->Homebrew/brew` 上游 Release：`7.0.22` → `7.0.23`（2026-12-28）

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `6f961776` (2026-12-29) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `6f961776` (2026-12-29) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `c02872fa` (2026-12-28) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `6f961776` (2026-12-29) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `a27af8b2` (2026-12-26) / 最新 tag: `dsh-v0.4.0-rc.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `24a8b598` (2026-12-28) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `0b81913c` (2026-12-29) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `c2f1faf3` (2026-12-28) | `7.0.23` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `ea5e247c` (2026-12-29) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `8c6ad1bc` (2026-12-28) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+35` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `e16a1c50` (2026-12-28) | `v0.0.44` | `0.0.45` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `18477f28` (2026-12-23) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `9a442fff` (2026-12-28) | `—` | `—` |  |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-tools` | `master`: `2fae61db` (2026-12-22) | `—` | `—` |  |
| `tzhazuma/vscode-android` | `coder/code-server` | `main`: `75186620` (2026-12-19) | `v4.151.0` | `—` |  |

## 3. 特殊来源（GNU FTP / npm）

| 来源 | 当前版本 | 附加信息 |
|---|---|---|
| GNU Octave FTP | `11.3.0` | 近期：10.2.0, 10.3.0, 11.1.0, 11.2.0, 11.3.0 |
| npm `@deepseek-ai/dsh` | `0.4.0-rc.1` | integrity `sha512-Z255EeeCHrUA7b/4Wp2nR0NvlpqN/rG2Yd3Axci4/7ddnvGd/gsjLcnGjVSIEDp07eav5ZRci3g16hSOmHbJfQ==` |

## 4. ArtCraft 官方在线目录覆盖检查（`launcher-catalog.toml`）

未出现在主页/移植目录中的应用标记为 **未移植（新候选）**。仅做跟踪与报告，不自动宣称已移植。

| ID | 上游仓库 | 类型 | 上游 Release | Cargo 版本 | 主页版本 | Android 移植覆盖 | 备注 |
|---|---|---|---|---|---|---|---|
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.26.0` | `0.24.6` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.27.0` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.27.0` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `0.3.0` | ✅ homepage/apps.js, ports/anicraft-android |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `v0.22.0` | `0.22.0` | `0.21.0` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.21.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.22.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `0.7.4` | ✅ homepage/apps.js, ports/texturecraft-android |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `0.5.0` | ✅ homepage/apps.js, ports/materialcraft-android |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.8.0` | `0.7.0` | ✅ homepage/apps.js, ports/craft-anything-android |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.1` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/stencilcraft-android |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/loopcraft-android |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `0.1.0` | ✅ homepage/apps.js, ports/boxcraft-android |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.76.0` | `0.76.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.44` | `0.0.45` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 7 | 0 | ✅ 已同步 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 5 | 落后 | — |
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
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 26 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 0 | ✅ 已同步 | — |
