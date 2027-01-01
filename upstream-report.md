# 上游跟踪报告

- 检查时间（UTC）：`2027-01-01T09:47:18.660854+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**25**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`bfa84a3f6a` → `94454b074b`（2026-12-31 → 2027-01-01）Merge #2295 into main
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`bfa84a3f6a` → `94454b074b`（2026-12-31 → 2027-01-01）Merge #2295 into main
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`0b1a7e06ba` → `c35d17966f`（2026-12-31 → 2027-01-01）Fix #94938: Transform cursor in multiple windows
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`bfa84a3f6a` → `94454b074b`（2026-12-31 → 2027-01-01）Merge #2295 into main
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`5ca2793db5` → `e89a106748`（2026-12-31 → 2027-01-01）Merge pull request #25296 from Homebrew/dependabot/bundler/Library/Homebrew/bundler-c915bea6dc
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`dcd6b9c1f7` → `73986fd1f4`（2027-01-01 → 2027-01-01）Merge pull request #336311 from Homebrew/bump-asc-7.27.0
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`a085b4133e` → `8577c73170`（2026-12-31 → 2027-01-01）ci(release): share one required-files check for nightly and release (#1179)
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`0acfaa796c` → `62658ce899`（2027-01-01 → 2027-01-01）bump(x11/telegram-desktop): 7.6.1
- • `catalog:anicraft`：HEAD `d13d4728` → `6bd6fa6d`
- • `catalog:boxcraft`：HEAD `36c9e370` → `2142c582`
- • `catalog:cadcraft`：HEAD `24bb8448` → `5c7814f2`
- • `catalog:deckcraft`：HEAD `cc48f797` → `5cd454d0`
- • `catalog:effectcraft`：HEAD `f04a5c40` → `c1977f19`
- • `catalog:figcraft`：HEAD `ef4bc8ec` → `c2cc302e`
- • `catalog:filmcraft`：HEAD `cd4a2fbd` → `8d2cd0e6`
- • `catalog:lightcraft`：HEAD `16f8634f` → `510d1413`
- • `catalog:loopcraft`：HEAD `bd367692` → `a4507f44`
- • `catalog:mailcraft`：HEAD `ad7fc4f0` → `5e07203f`
- • `catalog:materialcraft`：HEAD `90360b9e` → `7b035dfd`
- • `catalog:notecraft`：HEAD `a085b413` → `8577c731`
- • `catalog:photocraft`：HEAD `d3357753` → `8b1f1312`
- • `catalog:solidcraft`：HEAD `00b39ba4` → `7e4252ad`
- • `catalog:soundcraft`：HEAD `9d2f0958` → `0f5a88c4`
- • `catalog:vectorcraft`：HEAD `ca1cf912` → `984a9cef`
- • `catalog:wordcraft`：HEAD `d4c90251` → `fe0abc24`

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `94454b07` (2027-01-01) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `94454b07` (2027-01-01) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `c35d1796` (2027-01-01) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `94454b07` (2027-01-01) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `c66d0951` (2026-12-29) / 最新 tag: `dsh-v0.4.1-alpha.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `1a873a40` (2026-12-31) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `d57f5d50` (2026-12-31) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `e89a1067` (2027-01-01) | `7.0.25` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `73986fd1` (2027-01-01) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `00976840` (2026-12-29) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+51` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `8577c731` (2027-01-01) | `v0.0.46` | `0.0.46` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `1c6c7991` (2026-12-28) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `62658ce8` (2027-01-01) | `—` | `—` |  |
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
| `tzhazuma/brew` | `Homebrew/brew` | 10 | 11 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 34 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 5 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 3 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 20 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 9 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 22 | 落后 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 46 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 252 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 200 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 16 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 171 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 5 | 落后 | — |
