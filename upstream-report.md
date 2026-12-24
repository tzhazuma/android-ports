# 上游跟踪报告

- 检查时间（UTC）：`2026-12-24T08:52:25.973191+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**26**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**7**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`c2b16adb15` → `ad0fd3af2c`（2026-12-24 → 2026-12-24）chore(release): bump ArtCraft Launcher to 0.21.3 (#2219)
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`c2b16adb15` → `ad0fd3af2c`（2026-12-24 → 2026-12-24）chore(release): bump ArtCraft Launcher to 0.21.3 (#2219)
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`c2b16adb15` → `ad0fd3af2c`（2026-12-24 → 2026-12-24）chore(release): bump ArtCraft Launcher to 0.21.3 (#2219)
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`c1bec82ead` → `a98869b38b`（2026-12-23 → 2026-12-24）FEM : keep the typed thermal expansion coefficient
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`445fba243a` → `3879f06e36`（2026-12-23 → 2026-12-24）Merge pull request #25107 from Homebrew/bump-valid-prepared-edits
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`75c8a4ee76` → `7033dcf48d`（2026-12-24 → 2026-12-24）Merge pull request #334656 from wing328/patch-35
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`b5e0539977` → `16d0a5afab`（2026-12-23 → 2026-12-24）fix(print): release inbox ownership when the watcher stops (#1084)
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`15cf970804` → `737ee7771f`（2026-12-24 → 2026-12-24）bump(main/msedit): 2.1.0
- 📦 `cargo:tzhazuma/artcraft-android->storytold/craft-launcher` Cargo 版本：`0.21.2` → `0.21.3`
- 📦 `cargo:tzhazuma/artcraft-mobile-port->storytold/craft-launcher` Cargo 版本：`0.21.2` → `0.21.3`
- 📦 `cargo:tzhazuma/craft-launcher-android->storytold/craft-launcher` Cargo 版本：`0.21.2` → `0.21.3`
- • `catalog:boxcraft`：HEAD `07c0f8cb` → `338d35fa`
- • `catalog:cadcraft`：HEAD `1b1efe63` → `d852942a`
- 🚀 `catalog:craft-anything`：Cargo `0.7.0` → `0.8.0`，HEAD `7d7a8dc8` → `86d35637`
- • `catalog:designcraft`：HEAD `7676a818` → `ccbf05b3`
- • `catalog:figcraft`：HEAD `017c3492` → `ee4ddeba`
- • `catalog:lightcraft`：HEAD `21fdd12e` → `f3535bc9`
- • `catalog:loopcraft`：HEAD `f1c517b7` → `4202992a`
- • `catalog:mailcraft`：HEAD `016c539e` → `36c4c39d`
- • `catalog:notecraft`：HEAD `b5e05399` → `16d0a5af`
- • `catalog:pdfcraft`：HEAD `fa0281a6` → `63e48483`
- • `catalog:photocraft`：HEAD `bc2c8a32` → `f1707fe6`
- 🚀 `catalog:solidcraft`：Release `v0.70.0` → `v0.71.0`，Cargo `0.70.0` → `0.71.0`，HEAD `8eca8e51` → `8c3700b0`
- • `catalog:soundcraft`：HEAD `eea91ad5` → `897f8213`
- • `catalog:vectorcraft`：HEAD `a45786ef` → `fa9d1911`
- • `catalog:wordcraft`：HEAD `7ff9d95f` → `cc361f18`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `ad0fd3af` (2026-12-24) | `v0.21.2` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `ad0fd3af` (2026-12-24) | `v0.21.2` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `fd544825` (2026-12-23) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `ad0fd3af` (2026-12-24) | `v0.21.2` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `e018ed8b` (2026-12-23) / 最新 tag: `dsh-v0.4.0-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `a98869b3` (2026-12-24) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `75bd528a` (2026-12-23) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `3879f06e` (2026-12-24) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `7033dcf4` (2026-12-24) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `a0e318ca` (2026-12-22) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+24` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `16d0a5af` (2026-12-24) | `v0.0.42` | `0.0.42` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `abf197c3` (2026-12-23) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `737ee777` (2026-12-24) | `—` | `—` |  |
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
| `lightcraft` | `storytold/lightcraft` | official | `v0.23.0` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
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
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.71.0` | `0.71.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.19.0` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.42` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.2` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（7）**：`anicraft` (storytold/anicraft, release `v0.3.0`)、`texturecraft` (storytold/texturecraft, release `v0.7.4`)、`materialcraft` (storytold/materialcraft, release `v0.5.0`)、`craft-anything` (storytold/craft-anything, release `v0.7.0`)、`stencilcraft` (storytold/stencilcraft, release `v0.1.1`)、`loopcraft` (storytold/loopcraft, release `None`)、`boxcraft` (storytold/boxcraft, release `None`)

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 1 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 2 | 40 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 332 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 1 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 20 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 116 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 86 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 17 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 4 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 498 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 8 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 150 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 18 | 落后 | — |
