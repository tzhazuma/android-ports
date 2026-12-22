# 上游跟踪报告

- 检查时间（UTC）：`2026-12-22T16:04:57.713683+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**28**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**6**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`8430211c6a` → `98f90b64b5`（2026-12-19 → 2026-12-22）Merge pull request #2180 from Jeremy8776/feat/classic-card-v0209
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`8430211c6a` → `98f90b64b5`（2026-12-19 → 2026-12-22）Merge pull request #2180 from Jeremy8776/feat/classic-card-v0209
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`8430211c6a` → `98f90b64b5`（2026-12-19 → 2026-12-22）Merge pull request #2180 from Jeremy8776/feat/classic-card-v0209
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`27f8f8a5db` → `384dc89369`（2026-12-22 → 2026-12-22）BIM : ArchCovering set to show Parametric pattern on both top and bottom faces. (#34337)
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`0c0490b28f` → `9d1b49a577`（2026-12-22 → 2026-12-22）Merge pull request #4524 from tyrel/xlsx-negative-utc-offset
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`a0c65db78a` → `b6c08185c5`（2026-12-22 → 2026-12-22）Merge pull request #25100 from Homebrew/keep-unlinked-dependencies-unlinked
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`ed6580be98` → `92c37f24e0`（2026-12-22 → 2026-12-22）Merge pull request #334168 from Homebrew/bump-openshell-0.1.14
- 新增跟踪 `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main`：{"sha": "54e9c1ff76c9c4844569d90e18003cf6104edfe5", "date": "2026-12-22T15:02:51Z", "message": "Merge pull request #1104 from AlienTechSoftware/nightly/release-
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`1b27b62aa9` → `235844d86f`（2026-12-22 → 2026-12-22）bump(x11/telegram-desktop): 7.5.4
- 新增跟踪 `cargo:tzhazuma/notecraft-android->AlienTechSoftware/notecraft`：{"version": "0.0.42"}
- • `catalog:cadcraft`：HEAD `93abbfb5` → `ff7f6073`
- • `catalog:craft-anything`：HEAD `73b98654` → `1474e598`
- • `catalog:deckcraft`：HEAD `1263edbb` → `6e86994b`
- • `catalog:designcraft`：HEAD `c2cd1b47` → `150e4f48`
- • `catalog:effectcraft`：HEAD `b7fe108c` → `497566f8`
- • `catalog:figcraft`：HEAD `b7d74073` → `967c1d09`
- • `catalog:gridcraft`：HEAD `0c0490b2` → `9d1b49a5`
- • `catalog:lightcraft`：HEAD `11c7994e` → `86877ab8`
- • `catalog:loopcraft`：HEAD `17611dfa` → `9c64329d`
- 🚀 `catalog:notecraft`：Release `v0.0.41` → `v0.0.42`，Cargo `0.0.41` → `0.0.42`，HEAD `b44bddad` → `54e9c1ff`
- • `catalog:pdfcraft`：HEAD `e8278e3f` → `e455e2ec`
- • `catalog:photocraft`：HEAD `6c3c8d28` → `f304dd26`
- • `catalog:solidcraft`：HEAD `6a0e7c23` → `dce7e9b5`
- • `catalog:soundcraft`：HEAD `e4bd4a8e` → `92bc0cb5`
- • `catalog:stencilcraft`：HEAD `a737c936` → `4d5fef70`
- • `catalog:vectorcraft`：HEAD `c047d241` → `649f601a`
- • `catalog:wordcraft`：HEAD `485b2c25` → `5243244b`
- 新增跟踪 `release:tzhazuma/notecraft-android->AlienTechSoftware/notecraft`：{"tag": "v0.0.42", "published_at": "2026-12-22T15:50:45Z"}

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `98f90b64` (2026-12-22) | `v0.21.0` | `0.21.1` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `98f90b64` (2026-12-22) | `v0.21.0` | `0.21.1` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `d812e054` (2026-12-22) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `98f90b64` (2026-12-22) | `v0.21.0` | `0.21.1` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `9e7a0955` (2026-12-17) / 最新 tag: `dsh-v0.3.0-rc.4` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `384dc893` (2026-12-22) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `9d1b49a5` (2026-12-22) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `b6c08185` (2026-12-22) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `92c37f24` (2026-12-22) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `a0e318ca` (2026-12-22) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+24` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `54e9c1ff` (2026-12-22) | `v0.0.42` | `0.0.42` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `a03fc5bb` (2026-12-22) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `235844d8` (2026-12-22) | `—` | `—` |  |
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
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.24.6` | `0.15.1` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.24.2` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.12.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.23.0` | `0.23.0` | `0.13.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `v0.23.2` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
| `effectcraft` | `storytold/effectcraft` | official | `v0.27.0` | `0.27.1` | `0.16.1` | ✅ homepage/apps.js, patches/effectcraft-android |  |
| `anicraft` | `storytold/anicraft` | official | `v0.3.0` | `0.4.0` | `—` | ❌ **未移植（新候选）** |  |
| `designcraft` | `storytold/designcraft` | official | `v0.23.0` | `0.23.0` | `0.21.1` | ✅ homepage/apps.js, ports/designcraft-android |  |
| `figcraft` | `storytold/figcraft` | official | `v0.21.0` | `0.21.0` | `0.18.2` | ✅ homepage/apps.js, ports/figcraft-android |  |
| `wordcraft` | `storytold/wordcraft` | official | `v0.21.0` | `0.21.0` | `0.19.1` | ✅ homepage/apps.js, ports/wordcraft-android |  |
| `soundcraft` | `storytold/soundcraft` | official | `v0.21.0` | `0.21.0` | `0.20.2` | ✅ homepage/apps.js, ports/soundcraft-android |  |
| `deckcraft` | `storytold/deckcraft` | official | `v0.20.0` | `0.20.0` | `0.19.1` | ✅ homepage/apps.js, ports/deckcraft-android |  |
| `cadcraft` | `storytold/cadcraft` | official | `v0.22.1` | `0.22.1` | `0.21.1` | ✅ homepage/apps.js, ports/cadcraft-android |  |
| `gridcraft` | `storytold/gridcraft` | official | `v0.20.0` | `0.20.0` | `0.20.0` | ✅ homepage/apps.js, ports/gridcraft-android, tzhazuma/gridcraft-android |  |
| `texturecraft` | `storytold/texturecraft` | official | `v0.7.4` | `0.7.4` | `—` | ❌ **未移植（新候选）** |  |
| `materialcraft` | `storytold/materialcraft` | official | `v0.5.0` | `0.5.1` | `—` | ❌ **未移植（新候选）** |  |
| `craft-anything` | `storytold/craft-anything` | official | `v0.7.0` | `0.7.0` | `—` | ❌ **未移植（新候选）** |  |
| `stencilcraft` | `storytold/stencilcraft` | official | `—` | `0.1.0` | `—` | ❌ **未移植（新候选）** |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `—` | ❌ **未移植（新候选）** |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.69.1` | `0.69.0` | `0.45.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.18.0` | `0.19.0` | `0.13.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.42` | `0.0.42` | `—` | ✅ tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `v0.21.0` | `0.21.1` | `0.19.6` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（6）**：`anicraft` (storytold/anicraft, release `v0.3.0`)、`texturecraft` (storytold/texturecraft, release `v0.7.4`)、`materialcraft` (storytold/materialcraft, release `v0.5.0`)、`craft-anything` (storytold/craft-anything, release `v0.7.0`)、`stencilcraft` (storytold/stencilcraft, release `None`)、`loopcraft` (storytold/loopcraft, release `None`)

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 1 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 3 | 2 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 35 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 4 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 9 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 13 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 65 | 落后 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 26 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 5 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 14 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 24 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 177 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 14 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 11 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 373 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 5 | 落后 | — |
