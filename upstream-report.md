# 上游跟踪报告

- 检查时间（UTC）：`2026-12-29T09:37:38.391568+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**33**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`6f96177692` → `753409464e`（2026-12-29 → 2026-12-29）Set up the ArtCraft package repository from the .deb and .rpm (#2155)
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`6f96177692` → `753409464e`（2026-12-29 → 2026-12-29）Set up the ArtCraft package repository from the .deb and .rpm (#2155)
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`c02872fa9b` → `2911caba9b`（2026-12-28 → 2026-12-29）I18n: Cover more disabled hints with translation
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`6f96177692` → `753409464e`（2026-12-29 → 2026-12-29）Set up the ArtCraft package repository from the .deb and .rpm (#2155)
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`0b81913c10` → `2811faa27d`（2026-12-29 → 2026-12-29）Set up the ArtCraft package repository from the .deb and .rpm (#5735)
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`c2f1faf317` → `d7e4852e01`（2026-12-28 → 2026-12-29）Merge pull request #25213 from Homebrew/reduce-dependency-overhead
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`ea5e247c74` → `d107653d82`（2026-12-29 → 2026-12-29）Merge pull request #335596 from Homebrew/bump-tombi-1.12.11
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`18477f28df` → `43ac11129d`（2026-12-23 → 2026-12-29）maint: Use Octave coding guidelines with respect to BIST assert statements.
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`9a442fff54` → `b5510fea5a`（2026-12-28 → 2026-12-29）bump(main/picolisp): 26.12
- • `catalog:anicraft`：HEAD `47df9f34` → `92cf06aa`
- • `catalog:boxcraft`：HEAD `941317cd` → `afa30a26`
- • `catalog:cadcraft`：HEAD `19d6ab42` → `ded05075`
- • `catalog:craft-anything`：HEAD `d0ac0fb1` → `fdc5a5ad`
- • `catalog:deckcraft`：HEAD `b1698c3d` → `28d8cb94`
- • `catalog:designcraft`：HEAD `91a30a86` → `a7202d5b`
- • `catalog:effectcraft`：HEAD `1fd4d057` → `437900c5`
- • `catalog:figcraft`：HEAD `15d8d9f1` → `e6aa433d`
- • `catalog:filmcraft`：HEAD `d461c08c` → `df6f86f4`
- • `catalog:gridcraft`：HEAD `0b81913c` → `2811faa2`
- • `catalog:lightcraft`：HEAD `5265bb0b` → `2e1992c0`
- • `catalog:loopcraft`：HEAD `55fbb6e0` → `091f1254`
- • `catalog:mailcraft`：HEAD `9a957ff8` → `a36879e8`
- • `catalog:materialcraft`：HEAD `714b94df` → `38804af5`
- 🚀 `catalog:notecraft`：Release `v0.0.44` → `v0.0.45`
- 🚀 `catalog:pdfcraft`：Cargo `0.23.1` → `0.24.0`，HEAD `11c63631` → `82d2a941`
- • `catalog:photocraft`：HEAD `f28f42f9` → `9040bae0`
- 🚀 `catalog:solidcraft`：Cargo `0.76.0` → `0.77.0`，HEAD `70714547` → `ac20dbb7`
- • `catalog:soundcraft`：HEAD `41133363` → `2213956e`
- • `catalog:stencilcraft`：HEAD `a13bdc57` → `662994b2`
- • `catalog:texturecraft`：HEAD `7ab6ff43` → `d81788b0`
- • `catalog:vectorcraft`：HEAD `e3926874` → `cac0a05c`
- • `catalog:wordcraft`：HEAD `71e02ef6` → `4967264a`
- 🚀 `release:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` 上游 Release：`v0.0.44` → `v0.0.45`（2026-12-29）

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `75340946` (2026-12-29) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `75340946` (2026-12-29) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `2911caba` (2026-12-29) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `75340946` (2026-12-29) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `a27af8b2` (2026-12-26) / 最新 tag: `dsh-v0.4.0-rc.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `24a8b598` (2026-12-28) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `2811faa2` (2026-12-29) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `d7e4852e` (2026-12-29) | `7.0.23` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `d107653d` (2026-12-29) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `8c6ad1bc` (2026-12-28) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+35` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `e16a1c50` (2026-12-28) | `v0.0.45` | `0.0.45` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `43ac1112` (2026-12-29) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `b5510fea` (2026-12-29) | `—` | `—` |  |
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
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.24.0` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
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
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.76.0` | `0.77.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.45` | `0.0.45` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.3` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 7 | 2 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 34 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 2 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 2 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 245 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 3 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 3 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 16 | 落后 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 2 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 42 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 24 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 196 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 270 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 29 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 540 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 25 | 落后 | — |
