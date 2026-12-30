# 上游跟踪报告

- 检查时间（UTC）：`2026-12-30T09:21:41.858598+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**25**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`753409464e` → `231b36ba0d`（2026-12-29 → 2026-12-29）Merge pull request #2303 from davidmann4/feat/agent-folder
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`ae6115cbca` → `a488c27b8f`（2026-12-29 → 2026-12-30）Refactor: Port some compositor shaders into BSL
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`595b226fe4` → `929a297af6`（2026-12-29 → 2026-12-30）BIM: BIM_ProjectManager avoid multiple projects in same doc (#35006)
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`d7e4852e01` → `7b9a29e2e7`（2026-12-29 → 2026-12-30）Merge pull request #25253 from Homebrew/relocate-more-bottles
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`5342ee56b6` → `c308ffc565`（2026-12-30 → 2026-12-30）Merge pull request #335846 from Homebrew/bump-graphqlite-1.1.0
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`f139b84109` → `6c773131fb`（2026-12-30 → 2026-12-30）Merge pull request #1318 from AlienTechSoftware/fix/calculator-table-cells
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`e3b0ea234d` → `8b92ec16db`（2026-12-29 → 2026-12-30）Name a class, its constructor and its methods as such in help (bug #65259).
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`fad313df2f` → `607b53d9ac`（2026-12-29 → 2026-12-30）addpkg(x11/synfigstudio): 1.5.5
- 🚀 `catalog:anicraft`：Release `v0.3.0` → `v0.4.0`，HEAD `d541ee97` → `5e07c6a5`
- • `catalog:cadcraft`：HEAD `5bf3aa69` → `52be1627`
- • `catalog:craft-anything`：HEAD `fdc5a5ad` → `233d9462`
- • `catalog:deckcraft`：HEAD `28d8cb94` → `3ca720e0`
- • `catalog:effectcraft`：HEAD `41cdc403` → `79446981`
- • `catalog:figcraft`：HEAD `5b6d121f` → `cb77b119`
- • `catalog:filmcraft`：HEAD `df6f86f4` → `d38888bb`
- • `catalog:lightcraft`：HEAD `13f7f161` → `8951f946`
- • `catalog:loopcraft`：HEAD `bf893531` → `c18f9978`
- • `catalog:mailcraft`：HEAD `02af08e6` → `0996fb41`
- • `catalog:materialcraft`：HEAD `38804af5` → `02bde1cc`
- • `catalog:notecraft`：HEAD `f139b841` → `6c773131`
- • `catalog:photocraft`：HEAD `0af47016` → `18cbd3c0`
- • `catalog:solidcraft`：HEAD `7ccea04f` → `b9f9afac`
- • `catalog:soundcraft`：HEAD `2213956e` → `a8ef3c92`
- • `catalog:vectorcraft`：HEAD `39804dfd` → `0f0382f5`
- • `catalog:wordcraft`：HEAD `4967264a` → `1e855383`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `231b36ba` (2026-12-29) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `231b36ba` (2026-12-29) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `a488c27b` (2026-12-30) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `231b36ba` (2026-12-29) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `c66d0951` (2026-12-29) / 最新 tag: `dsh-v0.4.1-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `929a297a` (2026-12-30) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `a1cb89cd` (2026-12-29) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `7b9a29e2` (2026-12-30) | `7.0.24` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `c308ffc5` (2026-12-30) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `00976840` (2026-12-29) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+51` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `6c773131` (2026-12-30) | `v0.0.45` | `0.0.45` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `8b92ec16` (2026-12-30) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `607b53d9` (2026-12-30) | `—` | `—` |  |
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
| `anicraft` | `storytold/anicraft` | official | `v0.4.0` | `0.4.0` | `0.3.0` | ✅ homepage/apps.js, ports/anicraft-android |  |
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
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.77.0` | `0.77.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.45` | `0.0.45` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 5 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 8 | 21 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 66 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 1 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 1 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 11 | 落后 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 101 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 264 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 138 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 25 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 1112 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 28 | 落后 | — |
