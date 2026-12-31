# 上游跟踪报告

- 检查时间（UTC）：`2026-12-31T01:41:20.161732+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**33**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`231b36ba0d` → `d790c7a1a1`（2026-12-29 → 2026-12-30）Sync packaging/linux/postinst.sh with craft-common-actions#591 (#2307)
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`231b36ba0d` → `d790c7a1a1`（2026-12-29 → 2026-12-30）Sync packaging/linux/postinst.sh with craft-common-actions#591 (#2307)
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`a488c27b8f` → `c90c5498ec`（2026-12-30 → 2026-12-30）Revert "Docs: Python API: Update Sphinx and dependencies"
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`231b36ba0d` → `d790c7a1a1`（2026-12-29 → 2026-12-30）Sync packaging/linux/postinst.sh with craft-common-actions#591 (#2307)
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`929a297af6` → `ecfdf76a0b`（2026-12-30 → 2026-12-30）perf: use erase_if instead of iteration + erase
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`a1cb89cd18` → `5b4f12c124`（2026-12-29 → 2026-12-30）Merge pull request #6090 from adikshan11/require-headless-mcp-roots
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`7b9a29e2e7` → `eff6d9cb86`（2026-12-30 → 2026-12-30）Merge pull request #25265 from Homebrew/skip-stale-bumps
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`c308ffc565` → `6b5ceef6f6`（2026-12-30 → 2026-12-31）Merge pull request #336005 from Homebrew/qtbase-remove-pour_only
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`6c773131fb` → `838464acec`（2026-12-30 → 2026-12-31）Merge pull request #1330 from AlienTechSoftware/fix/sankey-drawing
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`607b53d9ac` → `14b4cf094b`（2026-12-30 → 2026-12-30）fix(x11/weston): enable DRM backend and Vulkan renderer, default to pixman
- 📦 `cargo:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` Cargo 版本：`0.0.45` → `0.0.46`
- 🚀 `catalog:anicraft`：Cargo `0.4.0` → `0.4.1`，HEAD `5e07c6a5` → `f61d51f8`
- • `catalog:boxcraft`：HEAD `2820eb9e` → `36c9e370`
- • `catalog:cadcraft`：HEAD `52be1627` → `7db6e1cc`
- • `catalog:craft-anything`：HEAD `233d9462` → `a1ec1e06`
- • `catalog:deckcraft`：HEAD `3ca720e0` → `f4be76ff`
- • `catalog:designcraft`：HEAD `a7202d5b` → `bb273c78`
- • `catalog:effectcraft`：HEAD `79446981` → `c2edff59`
- • `catalog:figcraft`：HEAD `cb77b119` → `b60d368a`
- • `catalog:filmcraft`：HEAD `d38888bb` → `fe83bcea`
- • `catalog:gridcraft`：HEAD `a1cb89cd` → `5b4f12c1`
- • `catalog:lightcraft`：HEAD `8951f946` → `72cf178b`
- • `catalog:loopcraft`：HEAD `c18f9978` → `9407cb04`
- • `catalog:materialcraft`：HEAD `02bde1cc` → `29729439`
- 🚀 `catalog:notecraft`：Cargo `0.0.45` → `0.0.46`，HEAD `6c773131` → `838464ac`
- • `catalog:pdfcraft`：HEAD `58b86511` → `04ca55ba`
- • `catalog:photocraft`：HEAD `18cbd3c0` → `dd26bb63`
- 🚀 `catalog:solidcraft`：Release `v0.77.0` → `v0.78.0`，Cargo `0.77.0` → `0.78.0`，HEAD `b9f9afac` → `c7f47579`
- • `catalog:soundcraft`：HEAD `a8ef3c92` → `777ad9ed`
- 🚀 `catalog:stencilcraft`：Cargo `0.1.1` → `0.1.2`，HEAD `58bd68a4` → `cc183533`
- • `catalog:texturecraft`：HEAD `d81788b0` → `b9d93a47`
- • `catalog:vectorcraft`：HEAD `0f0382f5` → `8c9343bc`
- • `catalog:wordcraft`：HEAD `1e855383` → `698928a4`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `d790c7a1` (2026-12-30) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `d790c7a1` (2026-12-30) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `c90c5498` (2026-12-30) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `d790c7a1` (2026-12-30) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `c66d0951` (2026-12-29) / 最新 tag: `dsh-v0.4.1-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `ecfdf76a` (2026-12-30) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `5b4f12c1` (2026-12-30) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `eff6d9cb` (2026-12-30) | `7.0.24` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `6b5ceef6` (2026-12-31) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `00976840` (2026-12-29) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+51` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `838464ac` (2026-12-31) | `v0.0.45` | `0.0.46` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `8b92ec16` (2026-12-30) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `14b4cf09` (2026-12-30) | `—` | `—` |  |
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
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.8.0` | `0.7.0` | ✅ homepage/apps.js, ports/craft-anything-android |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.1` | `0.1.2` | `0.1.1` | ✅ homepage/apps.js, ports/stencilcraft-android |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/loopcraft-android |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `0.1.0` | ✅ homepage/apps.js, ports/boxcraft-android |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.78.0` | `0.78.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.45` | `0.0.46` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 9 | 0 | ✅ 已同步 | — |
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
