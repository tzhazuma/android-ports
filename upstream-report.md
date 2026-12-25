# 上游跟踪报告

- 检查时间（UTC）：`2026-12-25T01:29:18.007640+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**35**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**7**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`ad0fd3af2c` → `8a049801e3`（2026-12-24 → 2026-12-24）Clear Rust 1.101 Clippy warnings in download progress (#2230)
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`ad0fd3af2c` → `8a049801e3`（2026-12-24 → 2026-12-24）Clear Rust 1.101 Clippy warnings in download progress (#2230)
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`fd54482548` → `5087d6fa7c`（2026-12-23 → 2026-12-24）Fix #168535: Cloth brush crash on meshes with hidden geometry
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`ad0fd3af2c` → `8a049801e3`（2026-12-24 → 2026-12-24）Clear Rust 1.101 Clippy warnings in download progress (#2230)
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`a98869b38b` → `f1fb305943`（2026-12-24 → 2026-12-24）Part: Setters for the Toroid's MajorRadius and MinorRadius
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`75bd528a46` → `88c5a8e30b`（2026-12-23 → 2026-12-24）Merge pull request #5971 from dotCooCoo/fix/clippy-1-101
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`3879f06e36` → `33bbbc4def`（2026-12-24 → 2026-12-24）Merge pull request #25149 from Homebrew/cask-audit-release-cooldown
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`7033dcf48d` → `86573f75e6`（2026-12-24 → 2026-12-25）Merge pull request #334796 from Homebrew/bump-inotify-tools-4.26.312
- `branch:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution:main` 分支 HEAD 移动：`a0e318ca22` → `fc54c7eab2`（2026-12-22 → 2026-12-24）Merge pull request #3312 from AurkoDatta/work
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`16d0a5afab` → `1cc3d41f51`（2026-12-24 → 2026-12-25）fix(ui): forget copied blocks when a section is sealed (#1203)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`abf197c3d8` → `f4e69f82c9`（2026-12-23 → 2026-12-24）diff: return empty matrix when order exceeds number of elements on working dimension (bug #68994).
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`737ee7771f` → `dc9a4465bc`（2026-12-24 → 2026-12-25）bump(main/lux-cli): 0.55.11
- • `catalog:anicraft`：HEAD `b7c4984d` → `863aabce`
- • `catalog:boxcraft`：HEAD `338d35fa` → `c5ad3bcd`
- • `catalog:cadcraft`：HEAD `d852942a` → `a585e52b`
- • `catalog:craft-anything`：HEAD `86d35637` → `ab960af7`
- • `catalog:deckcraft`：HEAD `d188f9f8` → `9b308ec5`
- • `catalog:designcraft`：HEAD `ccbf05b3` → `2031c067`
- • `catalog:effectcraft`：HEAD `dfa38e92` → `2a24a6de`
- • `catalog:figcraft`：HEAD `ee4ddeba` → `d638eafe`
- • `catalog:filmcraft`：HEAD `5a1dcee9` → `f34bf135`
- • `catalog:gridcraft`：HEAD `75bd528a` → `88c5a8e3`
- 🚀 `catalog:lightcraft`：Release `v0.23.0` → `v0.24.0`，Cargo `0.23.0` → `0.24.0`，HEAD `f3535bc9` → `19083c4f`
- • `catalog:loopcraft`：HEAD `4202992a` → `86e5e93b`
- • `catalog:mailcraft`：HEAD `36c4c39d` → `2eb844ea`
- • `catalog:materialcraft`：HEAD `0fdb194e` → `90845e4b`
- • `catalog:notecraft`：HEAD `16d0a5af` → `1cc3d41f`
- • `catalog:pdfcraft`：HEAD `63e48483` → `e8577e80`
- • `catalog:photocraft`：HEAD `f1707fe6` → `8514f6e4`
- 🚀 `catalog:solidcraft`：Release `v0.71.0` → `v0.72.0`，HEAD `8c3700b0` → `30a4195a`
- • `catalog:soundcraft`：HEAD `897f8213` → `8cc8c3dd`
- • `catalog:texturecraft`：HEAD `a05b5548` → `b7ce09a0`
- • `catalog:vectorcraft`：HEAD `fa9d1911` → `3fd3eb4b`
- • `catalog:wordcraft`：HEAD `cc361f18` → `2ae361dd`
- `pindelta:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution` 变化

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
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `33bbbc4d` (2026-12-24) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `86573f75` (2026-12-25) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `fc54c7ea` (2026-12-24) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+26` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `1cc3d41f` (2026-12-25) | `v0.0.42` | `0.0.42` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `f4e69f82` (2026-12-24) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `dc9a4465` (2026-12-25) | `—` | `—` |  |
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
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.24.6` | `0.24.6` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.27.0` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.27.0` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `—` | ❌ **未移植（新候选）** |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `v0.22.0` | `0.22.0` | `0.21.0` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.22.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `—` | ❌ **未移植（新候选）** |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `—` | ❌ **未移植（新候选）** |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.8.0` | `—` | ❌ **未移植（新候选）** |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.1` | `0.1.1` | `—` | ❌ **未移植（新候选）** |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `—` | ❌ **未移植（新候选）** |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `—` | ❌ **未移植（新候选）** |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.72.0` | `0.71.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.19.0` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.42` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.2` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（7）**：`anicraft` (storytold/anicraft, release `v0.3.0`)、`texturecraft` (storytold/texturecraft, release `v0.7.4`)、`materialcraft` (storytold/materialcraft, release `v0.5.0`)、`craft-anything` (storytold/craft-anything, release `v0.7.0`)、`stencilcraft` (storytold/stencilcraft, release `v0.1.1`)、`loopcraft` (storytold/loopcraft, release `None`)、`boxcraft` (storytold/boxcraft, release `None`)

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 9 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 2 | 76 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 503 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 2 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 62 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 36 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 1 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 178 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 2 | 落后 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 22 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 427 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 22 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 445 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 970 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 36 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 2063 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 51 | 落后 | — |
