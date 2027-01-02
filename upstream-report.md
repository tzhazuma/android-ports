# 上游跟踪报告

- 检查时间（UTC）：`2027-01-02T09:10:25.790766+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**31**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`94454b074b` → `69f6f0ac1d`（2027-01-01 → 2027-01-01）Merge pull request #2240 from sadoMasupilami/drop-unused-egui-patches
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`94454b074b` → `69f6f0ac1d`（2027-01-01 → 2027-01-01）Merge pull request #2240 from sadoMasupilami/drop-unused-egui-patches
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`94454b074b` → `69f6f0ac1d`（2027-01-01 → 2027-01-01）Merge pull request #2240 from sadoMasupilami/drop-unused-egui-patches
- `branch:tzhazuma/dsh-android->deepseek-ai/deepseek-harness:master` 分支 HEAD 移动：`c66d095128` → `361c7c02f1`（2026-12-29 → 2027-01-01）Merge pull request #11653 from deepseek-harness/worktree-release-vendor-0.4.1-alpha.2
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`1a873a4062` → `aba97a7aed`（2026-12-31 → 2027-01-02）Merge pull request #35419 from Lgt2x/robot-warn
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`e89a106748` → `e75435f39a`（2027-01-01 → 2027-01-02）Merge pull request #25302 from Homebrew/upgrade-summary-dependencies
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`73986fd1f4` → `ad44a3b345`（2027-01-01 → 2027-01-02）Merge pull request #336281 from Homebrew/bump-muparser-2.4.0
- `branch:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution:main` 分支 HEAD 移动：`0097684076` → `28744e03fa`（2026-12-29 → 2027-01-02）Merge pull request #3310 from Claniel/fix-ttl-combinational-hdl
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`8577c73170` → `70b8bbf9b9`（2027-01-01 → 2027-01-02）Translate sticker names and add brand logo stickers (#1384)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`1c6c799180` → `76642ae089`（2026-12-28 → 2027-01-01）Call overloaded operators for the number of outputs requested (bug #69134).
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`62658ce899` → `7aee6cf319`（2027-01-01 → 2027-01-02）fix(main/hk): fix 32-bit Android build in vendored clx (#34829)
- 📦 `cargo:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` Cargo 版本：`0.0.46` → `0.0.47`
- • `catalog:cadcraft`：HEAD `5c7814f2` → `96180321`
- • `catalog:designcraft`：HEAD `f141dd47` → `1ce3dd97`
- • `catalog:effectcraft`：HEAD `c1977f19` → `7f5819a1`
- • `catalog:figcraft`：HEAD `c2cc302e` → `c46789e1`
- • `catalog:filmcraft`：HEAD `8d2cd0e6` → `35d922e2`
- • `catalog:lightcraft`：HEAD `510d1413` → `b7c2a0a5`
- • `catalog:loopcraft`：HEAD `a4507f44` → `385e979a`
- 🚀 `catalog:mailcraft`：Release `v0.19.0` → `v0.20.0`，Cargo `0.20.0-rc.1` → `0.20.0`，HEAD `5e07203f` → `35ff1c58`
- • `catalog:materialcraft`：HEAD `7b035dfd` → `5c6c0ed1`
- 🚀 `catalog:notecraft`：Release `v0.0.46` → `v0.0.47`，Cargo `0.0.46` → `0.0.47`，HEAD `8577c731` → `70b8bbf9`
- • `catalog:pdfcraft`：HEAD `04ca55ba` → `85451280`
- • `catalog:photocraft`：HEAD `8b1f1312` → `5b8931c2`
- 🚀 `catalog:solidcraft`：Release `v0.79.0` → `v0.80.0`，Cargo `0.79.0` → `0.80.0`，HEAD `7e4252ad` → `4efe8b2f`
- • `catalog:soundcraft`：HEAD `0f5a88c4` → `5c62940b`
- • `catalog:texturecraft`：HEAD `f686eb02` → `081b8f77`
- • `catalog:vectorcraft`：HEAD `984a9cef` → `743af107`
- `pindelta:tzhazuma/logisim-evolution-mobile->logisim-evolution/logisim-evolution` 变化
- 🚀 `release:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` 上游 Release：`v0.0.46` → `v0.0.47`（2027-01-01）
- `top-tag:tzhazuma/dsh-android->deepseek-ai/deepseek-harness` 变化

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `69f6f0ac` (2027-01-01) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `69f6f0ac` (2027-01-01) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `c35d1796` (2027-01-01) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `69f6f0ac` (2027-01-01) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `361c7c02` (2027-01-01) / 最新 tag: `dsh-v0.4.1-alpha.2` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `aba97a7a` (2027-01-02) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `d57f5d50` (2026-12-31) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `e75435f3` (2027-01-02) | `7.0.25` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `ad44a3b3` (2027-01-02) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `28744e03` (2027-01-02) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+62` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `70b8bbf9` (2027-01-02) | `v0.0.47` | `0.0.47` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `76642ae0` (2027-01-01) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `7aee6cf3` (2027-01-02) | `—` | `—` |  |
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
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.80.0` | `0.80.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.20.0` | `0.20.0` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.47` | `0.0.47` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 9 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 10 | 62 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 460 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 7 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 3 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 380 | 落后 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 17 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 27 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 57 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 102 | 落后 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 506 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 13 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 1111 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 1164 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 57 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 502 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 5 | 落后 | — |
