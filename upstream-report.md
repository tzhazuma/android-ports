# 上游跟踪报告

- 检查时间（UTC）：`2026-12-30T01:40:58.221691+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**30**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`753409464e` → `231b36ba0d`（2026-12-29 → 2026-12-29）Merge pull request #2303 from davidmann4/feat/agent-folder
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`2911caba9b` → `ae6115cbca`（2026-12-29 → 2026-12-29）Geometry Nodes: Optimize VArray usage in Instance on Points node
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`753409464e` → `231b36ba0d`（2026-12-29 → 2026-12-29）Merge pull request #2303 from davidmann4/feat/agent-folder
- `branch:tzhazuma/dsh-android->deepseek-ai/deepseek-harness:master` 分支 HEAD 移动：`a27af8b272` → `c66d095128`（2026-12-26 → 2026-12-29）Merge pull request #11485 from deepseek-harness/worktree-release-vendor-0.4.1-alpha.1
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`24a8b598b0` → `595b226fe4`（2026-12-28 → 2026-12-29）TechDraw BaseGeom: create BSpline for rational Bézier (#35348)
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`2811faa27d` → `a1cb89cd18`（2026-12-29 → 2026-12-29）Merge #3982 into main
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`d107653d82` → `5342ee56b6`（2026-12-29 → 2026-12-30）Merge pull request #335780 from Homebrew/bump-doxygen-1.19.0
- `branch:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution:main` 分支 HEAD 移动：`8c6ad1bcb4` → `0097684076`（2026-12-28 → 2026-12-29）Merge pull request #3272 from Labu1/repodestek/issue-34
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`e16a1c503b` → `f139b84109`（2026-12-28 → 2026-12-30）fix(ui): use the clipboard for Shift+Delete and Insert keys on Linux (#1307)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`43ac11129d` → `e3b0ea234d`（2026-12-29 → 2026-12-29）test: Correct the expected results of cellfun tests for bug #53811.
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`b5510fea5a` → `fad313df2f`（2026-12-29 → 2026-12-29）fix(main/arpack-ng): link with -Bsymbolic to fix the build
- • `catalog:anicraft`：HEAD `92cf06aa` → `d541ee97`
- • `catalog:boxcraft`：HEAD `afa30a26` → `2820eb9e`
- • `catalog:cadcraft`：HEAD `ded05075` → `5bf3aa69`
- • `catalog:effectcraft`：HEAD `437900c5` → `41cdc403`
- • `catalog:figcraft`：HEAD `e6aa433d` → `5b6d121f`
- • `catalog:gridcraft`：HEAD `2811faa2` → `a1cb89cd`
- • `catalog:lightcraft`：HEAD `2e1992c0` → `13f7f161`
- • `catalog:loopcraft`：HEAD `091f1254` → `bf893531`
- • `catalog:mailcraft`：HEAD `a36879e8` → `02af08e6`
- • `catalog:notecraft`：HEAD `e16a1c50` → `f139b841`
- • `catalog:pdfcraft`：HEAD `82d2a941` → `58b86511`
- 🚀 `catalog:photocraft`：Release `v0.24.6` → `v0.25.0`，HEAD `9040bae0` → `0af47016`
- 🚀 `catalog:solidcraft`：Release `v0.76.0` → `v0.77.0`，HEAD `ac20dbb7` → `7ccea04f`
- • `catalog:stencilcraft`：HEAD `662994b2` → `58bd68a4`
- • `catalog:vectorcraft`：HEAD `cac0a05c` → `39804dfd`
- `pindelta:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution` 变化
- 🚀 `release:tzhazuma/homebrew-py->Homebrew/brew` 上游 Release：`7.0.23` → `7.0.24`（2026-12-29）
- 📦 `special:npm:@deepseek-ai/dsh` 版本：`0.4.0-rc.1` → `0.4.0-rc.2`
- `top-tag:tzhazuma/dsh-android->deepseek-ai/deepseek-harness` 变化

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` |  | `—` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `231b36ba` (2026-12-29) | `—` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `ae6115cb` (2026-12-29) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `231b36ba` (2026-12-29) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `c66d0951` (2026-12-29) / 最新 tag: `dsh-v0.4.1-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `595b226f` (2026-12-29) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `a1cb89cd` (2026-12-29) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` |  | `7.0.24` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `5342ee56` (2026-12-30) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `00976840` (2026-12-29) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+51` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `f139b841` (2026-12-30) | `v0.0.45` | `0.0.45` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `e3b0ea23` (2026-12-29) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `fad313df` (2026-12-29) | `—` | `—` |  |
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
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.27.0` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.24.0` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.27.0` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `0.3.0` | ✅ homepage/apps.js, ports/anicraft-android |  |
| `designcraft` | `storytold/designcraft` | official | `—` | `0.23.0` | `0.23.0` | ✅ homepage/apps.js, ports/designcraft-android |  |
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
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.77.0` | `0.77.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.45` | `0.0.45` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `—` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 7 | 34 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 12 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 0 | ✅ 已同步 | — |
