# 上游跟踪报告

- 检查时间（UTC）：`2026-12-23T04:58:31.530270+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**32**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**7**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`ea4824d2a3` → `2841397ebf`（2026-12-22 → 2026-12-23）Merge pull request #2152 from dylanmtaylor/feat/2147-switch-format
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`ea4824d2a3` → `2841397ebf`（2026-12-22 → 2026-12-23）Merge pull request #2152 from dylanmtaylor/feat/2147-switch-format
- `branch:tzhazuma/blender-android->blender/blender:main` 分支 HEAD 移动：`c424b0dabb` → `23eeb275b8`（2026-12-22 → 2026-12-23）Fix #168149: Decomposed Korean text drawn as separate characters
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`ea4824d2a3` → `2841397ebf`（2026-12-22 → 2026-12-23）Merge pull request #2152 from dylanmtaylor/feat/2147-switch-format
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`384dc89369` → `984d1a3384`（2026-12-22 → 2026-12-22）Merge pull request #35229 from tonyalaribe/macos-qt-6.12.1-a11y-crash
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`9d1b49a577` → `c69c968a3e`（2026-12-22 → 2026-12-23）Merge #4966 into main
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`9fa33dfcda` → `fd5afbb478`（2026-12-22 → 2026-12-23）Merge pull request #25118 from leaneiro/bundle-add-missing-newline
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`21084155a3` → `075644508f`（2026-12-22 → 2026-12-23）Merge pull request #334344 from pulumi-bot/bump-pulumi-3.283.0
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`e4a843cde3` → `8d61702d3b`（2026-12-22 → 2026-12-23）Merge pull request #1108 from AlienTechSoftware/fix/mixed-font-baseline/1092
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`aaeabc28ad` → `d6e534f5b0`（2026-12-22 → 2026-12-23）bump(main/iproute2): 7.4.0
- • `catalog:anicraft`：HEAD `a718dd1e` → `f6737c57`
- 新增跟踪 `catalog:boxcraft`：{"repo": "storytold/boxcraft", "release_tag": null, "cargo_version": "0.1.0", "head_sha": "aef455c5ec0ccbe05a507a2521fd64a850e51e2d"}
- • `catalog:cadcraft`：HEAD `ff7f6073` → `c57d3fcc`
- • `catalog:craft-anything`：HEAD `1474e598` → `e34e7620`
- • `catalog:deckcraft`：HEAD `6e86994b` → `85ace087`
- • `catalog:designcraft`：HEAD `150e4f48` → `db3ee3d1`
- • `catalog:effectcraft`：HEAD `e11ba281` → `cdb77433`
- • `catalog:figcraft`：HEAD `7c677922` → `8a5c462f`
- • `catalog:gridcraft`：HEAD `9d1b49a5` → `c69c968a`
- • `catalog:lightcraft`：HEAD `86877ab8` → `90e65238`
- • `catalog:mailcraft`：HEAD `a0551135` → `acfeb727`
- • `catalog:notecraft`：HEAD `e4a843cd` → `8d61702d`
- • `catalog:pdfcraft`：HEAD `6747a652` → `82874252`
- • `catalog:photocraft`：HEAD `ada19dd9` → `None`
- 🚀 `catalog:solidcraft`：Release `v0.69.1` → `v0.70.0`，HEAD `849ca61b` → `38e65ae6`
- • `catalog:soundcraft`：HEAD `f8c9e64d` → `71eee85c`
- 🚀 `catalog:stencilcraft`：Release `None` → `v0.1.0`，HEAD `4d5fef70` → `a211239a`
- • `catalog:vectorcraft`：HEAD `17a11391` → `52562a34`
- 🚀 `catalog:wordcraft`：Cargo `0.21.0` → `0.22.0`，HEAD `db15f101` → `26d357a1`
- 🚀 `release:tzhazuma/artcraft-android->storytold/craft-launcher` 上游 Release：`v0.21.0` → `v0.21.1`（2026-12-22）
- 🚀 `release:tzhazuma/artcraft-mobile-port->storytold/craft-launcher` 上游 Release：`v0.21.0` → `v0.21.1`（2026-12-22）
- 🚀 `release:tzhazuma/craft-launcher-android->storytold/craft-launcher` 上游 Release：`v0.21.0` → `v0.21.1`（2026-12-22）

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `2841397e` (2026-12-23) | `v0.21.1` | `0.21.1` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `2841397e` (2026-12-23) | `v0.21.1` | `0.21.1` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `23eeb275` (2026-12-23) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `2841397e` (2026-12-23) | `v0.21.1` | `0.21.1` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `9e7a0955` (2026-12-17) / 最新 tag: `dsh-v0.3.0-rc.4` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `984d1a33` (2026-12-22) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `c69c968a` (2026-12-23) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `fd5afbb4` (2026-12-23) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `07564450` (2026-12-23) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `a0e318ca` (2026-12-22) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+24` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `8d61702d` (2026-12-23) | `v0.0.42` | `0.0.42` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `a03fc5bb` (2026-12-22) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `d6e534f5` (2026-12-23) | `—` | `—` |  |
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
| `wordcraft` | `storytold/wordcraft` | official | `v0.21.0` | `0.22.0` | `0.21.0` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.21.0` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.22.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `—` | ❌ **未移植（新候选）** |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `—` | ❌ **未移植（新候选）** |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.7.0` | `—` | ❌ **未移植（新候选）** |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `v0.1.0` | `0.1.0` | `—` | ❌ **未移植（新候选）** |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `—` | ❌ **未移植（新候选）** |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `—` | ❌ **未移植（新候选）** |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.70.0` | `0.69.0` | `0.45.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.18.0` | `0.19.0` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.42` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.1` | `0.21.1` | `0.21.0` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（7）**：`anicraft` (storytold/anicraft, release `v0.3.0`)、`texturecraft` (storytold/texturecraft, release `v0.7.4`)、`materialcraft` (storytold/materialcraft, release `v0.5.0`)、`craft-anything` (storytold/craft-anything, release `v0.7.0`)、`stencilcraft` (storytold/stencilcraft, release `v0.1.0`)、`loopcraft` (storytold/loopcraft, release `None`)、`boxcraft` (storytold/boxcraft, release `None`)

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 5 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 3 | 24 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 112 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 10 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 6 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 1552 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 45 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 78 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 24 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 144 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 38 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 288 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 249 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 39 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 1192 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 28 | 落后 | — |
