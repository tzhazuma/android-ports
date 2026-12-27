# 上游跟踪报告

- 检查时间（UTC）：`2026-12-27T01:29:12.722858+00:00`
- 状态模式：与上次已提交状态对比
- 本次检测到的上游增量变化数：**34**
- 当前未移植新候选数（ArtCraft 在线目录内无 Android 覆盖目录的应用）：**0**

## 1. 本次增量变化

- `branch:tzhazuma/artcraft-android->storytold/craft-launcher:main` 分支 HEAD 移动：`1bd3896b6b` → `745bd19cbc`（2026-12-25 → 2026-12-26）Merge pull request #2274 from benandez/fix/helper-install-batch
- `branch:tzhazuma/artcraft-mobile-port->storytold/craft-launcher:main` 分支 HEAD 移动：`1bd3896b6b` → `745bd19cbc`（2026-12-25 → 2026-12-26）Merge pull request #2274 from benandez/fix/helper-install-batch
- `branch:tzhazuma/craft-launcher-android->storytold/craft-launcher:main` 分支 HEAD 移动：`1bd3896b6b` → `745bd19cbc`（2026-12-25 → 2026-12-26）Merge pull request #2274 from benandez/fix/helper-install-batch
- `branch:tzhazuma/dsh-android->deepseek-ai/deepseek-harness:master` 分支 HEAD 移动：`22f5e5ba5f` → `a27af8b272`（2026-12-26 → 2026-12-26）Merge pull request #11261 from deepseek-harness/update_welcome_version
- `branch:tzhazuma/freecad-android->FreeCAD/FreeCAD:main` 分支 HEAD 移动：`baf5903fc0` → `b7798bddfe`（2026-12-26 → 2026-12-26）[Gui] findObjectsOfTypeInBox looks up an element without regex
- `branch:tzhazuma/gridcraft-android->storytold/gridcraft:main` 分支 HEAD 移动：`e21e9d49cb` → `d9eafe113e`（2026-12-26 → 2026-12-26）Merge pull request #3337 from smittie2000/fix/no-desktop-start
- `branch:tzhazuma/homebrew-py->Homebrew/brew:main` 分支 HEAD 移动：`7b69e9a0f4` → `cafa0301ad`（2026-12-25 → 2026-12-26）Merge pull request #25157 from Homebrew/rubocop-class-length-default
- `branch:tzhazuma/homebrew-py->Homebrew/homebrew-core:main` 分支 HEAD 移动：`cd48aced25` → `ab67d14b47`（2026-12-26 → 2026-12-27）Merge pull request #334804 from Homebrew/bump-djlint-1.54.12
- `branch:tzhazuma/notecraft-android->AlienTechSoftware/notecraft:main` 分支 HEAD 移动：`bfc91e77fb` → `ad57cd0bf9`（2026-12-26 → 2026-12-26）fix(xtask): leave vendor/ out of the hooks' format check (#1277)
- `branch:tzhazuma/octave-android->gnu-octave/octave:default` 分支 HEAD 移动：`f4e69f82c9` → `c0d181ddc4`（2026-12-24 → 2026-12-25）Allow == and != between integers and complex values, as Matlab does.
- `branch:tzhazuma/termux-relocated-fixes->termux/termux-packages:master` 分支 HEAD 移动：`c67d81fbf8` → `472ba65544`（2026-12-26 → 2026-12-27）bump(main/onefetch): 3.6.0
- 📦 `cargo:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` Cargo 版本：`0.0.43` → `0.0.44`
- • `catalog:anicraft`：HEAD `714c782c` → `411aee74`
- • `catalog:boxcraft`：HEAD `05384a8c` → `36dec004`
- • `catalog:cadcraft`：HEAD `e98095b2` → `9b81d8a6`
- • `catalog:craft-anything`：HEAD `1ef34927` → `fa670de0`
- 🚀 `catalog:deckcraft`：Release `v0.20.0` → `v0.21.0`，HEAD `79d2ea4f` → `5231addc`
- • `catalog:designcraft`：HEAD `b9af604b` → `cde67fbb`
- • `catalog:figcraft`：HEAD `c728e39d` → `747f8009`
- • `catalog:gridcraft`：HEAD `e21e9d49` → `d9eafe11`
- • `catalog:lightcraft`：HEAD `2c204b43` → `1abf8c58`
- • `catalog:loopcraft`：HEAD `b8c44d83` → `fdfc86ce`
- • `catalog:mailcraft`：HEAD `95d1ea54` → `1c1b7860`
- 🚀 `catalog:notecraft`：Release `v0.0.43` → `v0.0.44`，Cargo `0.0.43` → `0.0.44`，HEAD `bfc91e77` → `ad57cd0b`
- 🚀 `catalog:pdfcraft`：Release `v0.23.2` → `None`，HEAD `aa269c3a` → `None`
- • `catalog:photocraft`：HEAD `be38fb56` → `751970f7`
- 🚀 `catalog:solidcraft`：Release `v0.73.0` → `v0.74.0`，Cargo `0.73.0` → `0.74.0`，HEAD `f679db30` → `38ee513f`
- • `catalog:soundcraft`：HEAD `28eaf0cb` → `7f2d7867`
- 🚀 `catalog:stencilcraft`：Release `v0.1.1` → `None`
- • `catalog:vectorcraft`：HEAD `99649aa8` → `ab3e92b7`
- • `catalog:wordcraft`：HEAD `f3e32b1f` → `b7252ea9`
- 🚀 `release:tzhazuma/notecraft-android->AlienTechSoftware/notecraft` 上游 Release：`v0.0.43` → `v0.0.44`（2026-12-26）
- 📦 `special:npm:@deepseek-ai/dsh` 版本：`0.3.0-rc.4` → `0.3.0-rc.5`
- `top-tag:tzhazuma/dsh-android->deepseek-ai/deepseek-harness` 变化

## 2. 各移植仓库对应的上游状态

| 移植仓库 | 上游仓库 | 分支跟踪（短 SHA / 日期） | 最新 Release | Cargo 版本 | 说明 |
|---|---|---|---|---|---|
| `tzhazuma/artcraft-android` | `storytold/craft-launcher` | `main`: `745bd19c` (2026-12-26) | `v0.21.3` | `0.21.3` | Per-app upstreams come from launcher-catalog.toml in craft_catalog section |
| `tzhazuma/artcraft-mobile-port` | `storytold/craft-launcher` | `main`: `745bd19c` (2026-12-26) | `v0.21.3` | `0.21.3` | Guide + experimental patches; per-app catalog tracked above |
| `tzhazuma/blender-android` | `blender/blender` | `android`: `2ca6aa7b` (2026-11-30)<br>`main`: `322b32c6` (2026-12-25) / 最新 tag: `v5.3.1` | `—` | `—` | Tracks official blender android branch and newest version tags |
| `tzhazuma/craft-launcher-android` | `storytold/craft-launcher` | `main`: `745bd19c` (2026-12-26) | `v0.21.3` | `0.21.3` |  |
| `tzhazuma/dsh-android` | `deepseek-ai/deepseek-harness` | `master`: `a27af8b2` (2026-12-26) / 最新 tag: `dsh-v0.4.0-rc.1` | `—` | `—` | dsh ships pre-release tags (e.g. dsh-v0.3.0-rc.4); npm latest is authoritative |
| `tzhazuma/freecad-android` | `FreeCAD/FreeCAD` | `main`: `b7798bdd` (2026-12-26) | `26.3` | `—` | Compare FreeCAD release 26.3 and main HEAD; full APK needs Qt/OCCT prefix rebuild |
| `tzhazuma/gridcraft-android` | `storytold/gridcraft` | `main`: `d9eafe11` (2026-12-26) | `v0.20.0` | `0.20.0` |  |
| `tzhazuma/homebrew-py` | `Homebrew/brew` | `main`: `cafa0301` (2026-12-26) | `7.0.22` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/homebrew-py` | `Homebrew/homebrew-core` | `main`: `ab67d14b` (2026-12-27) | `—` | `—` | homebrew-py also runs its own weekly track-upstream.yml |
| `tzhazuma/logisim-evolution-mobile` | `logisim-evolution/logisim-evolution` | `main`: `df5c496a` (2026-12-25) | `v5.1.0` | `—` | Reference commit is behavioral reference for clean-room mobile model; check upstream drift 距行为参考提交 `+28` 个上游提交。 |
| `tzhazuma/notecraft-android` | `AlienTechSoftware/notecraft` | `main`: `ad57cd0b` (2026-12-26) | `v0.0.44` | `0.0.44` | Community NoteCraft app from launcher catalog (package com.alientechsoftware.notecraft); official upstream android/ crate build |
| `tzhazuma/octave-android` | `gnu-octave/octave` | `default`: `c0d181dd` (2026-12-25) | `—` | `—` | Version authority is ftp.gnu.org tarball release (11.3.0 at baseline) |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-packages` | `master`: `472ba655` (2026-12-27) | `—` | `—` |  |
| `tzhazuma/termux-relocated-fixes` | `termux/termux-tools` | `master`: `2fae61db` (2026-12-22) | `—` | `—` |  |
| `tzhazuma/vscode-android` | `coder/code-server` | `main`: `75186620` (2026-12-19) | `v4.151.0` | `—` |  |

## 3. 特殊来源（GNU FTP / npm）

| 来源 | 当前版本 | 附加信息 |
|---|---|---|
| GNU Octave FTP | `11.3.0` | 近期：10.2.0, 10.3.0, 11.1.0, 11.2.0, 11.3.0 |
| npm `@deepseek-ai/dsh` | `0.3.0-rc.5` | integrity `sha512-EhmlJGikusfAdsk1JNXL6xZB56KL534ABYAzPFAX+/iRoiJuWrFE1ODtIp3goasOMCK6bVOShf0CNhHvO3K85g==` |

## 4. ArtCraft 官方在线目录覆盖检查（`launcher-catalog.toml`）

未出现在主页/移植目录中的应用标记为 **未移植（新候选）**。仅做跟踪与报告，不自动宣称已移植。

| ID | 上游仓库 | 类型 | 上游 Release | Cargo 版本 | 主页版本 | Android 移植覆盖 | 备注 |
|---|---|---|---|---|---|---|---|
| `photocraft` | `storytold/photocraft` | official | `v0.24.6` | `0.24.6` | `0.24.6` | ✅ homepage/apps.js, patches/photocraft-android |  |
| `vectorcraft` | `storytold/vectorcraft` | official | `v0.27.0` | `0.25.3` | `0.27.0` | ✅ homepage/apps.js, ports/vectorcraft-android |  |
| `filmcraft` | `storytold/filmcraft` | official | `v0.21.1` | `0.21.1` | `0.21.1` | ✅ homepage/apps.js, patches/filmcraft-android |  |
| `lightcraft` | `storytold/lightcraft` | official | `v0.24.0` | `0.24.0` | `0.23.0` | ✅ homepage/apps.js, patches/lightcraft-android |  |
| `pdfcraft` | `storytold/pdfcraft` | official | `—` | `0.23.1` | `—` | ✅ patches/printcraft-android | 上游仓库名为 pdfcraft，套件展示名为 PrintCraft |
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
| `stencilcraft` | `storytold/stencilcraft` | official | `—` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/stencilcraft-android |  |
| `loopcraft` | `storytold/loopcraft` | official | `—` | `0.1.1` | `0.1.1` | ✅ homepage/apps.js, ports/loopcraft-android |  |
| `boxcraft` | `storytold/boxcraft` | official | `—` | `0.1.0` | `0.1.0` | ✅ homepage/apps.js, ports/boxcraft-android |  |
| `solidcraft` | `tangency-labs/solidcraft` | community | `v0.74.0` | `0.74.0` | `0.70.0` | ✅ homepage/apps.js, ports/solidcraft-android, patches/solidcraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `mailcraft` | `UCSLabs/mailcraft` | community | `v0.19.0` | `0.20.0-rc.1` | `0.18.0` | ✅ homepage/apps.js, ports/mailcraft-android, patches/mailcraft-android | 上游当前仓库 UCSLabs/mailcraft（早期目录曾写 UCS-Care-Group/mailcraft） |
| `notecraft` | `AlienTechSoftware/notecraft` | community | `v0.0.44` | `0.0.44` | `0.0.42` | ✅ homepage/apps.js, tzhazuma/notecraft-android | 社区应用（来源见上游 repo 与 catalog） |
| `craft-launcher` | `storytold/craft-launcher` | launcher | `—` | `0.21.3` | `0.21.1` | ✅ artcraft-android launcher port, craft-launcher-android standalone | 套件启动器本体（catalog 之外单独跟踪） |

**未移植候选（0）**：无（目录内应用均已有对应移植目录）

## 5. tzhazuma 相关 fork 同步状态

`ahead_by` 为 fork 本地提交数；`ahead_by = 0` 的纯 fork 可安全快进。

| Fork | 上游 | ahead | behind | 状态 | 自动同步结果 |
|---|---|---|---|---|---|
| `tzhazuma/FreeCAD` | `FreeCAD/FreeCAD` | 0 | 3 | 落后 | — |
| `tzhazuma/brew` | `Homebrew/brew` | 2 | 33 | 分叉 | — |
| `tzhazuma/cadcraft` | `storytold/cadcraft` | 0 | 133 | 落后 | — |
| `tzhazuma/craft-launcher` | `storytold/craft-launcher` | 0 | 5 | 落后 | — |
| `tzhazuma/deckcraft` | `storytold/deckcraft` | 0 | 26 | 落后 | — |
| `tzhazuma/deepseek-harness` | `deepseek-ai/deepseek-harness` | 0 | 281 | 落后 | — |
| `tzhazuma/designcraft` | `storytold/designcraft` | 0 | 25 | 落后 | — |
| `tzhazuma/effectcraft` | `storytold/effectcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/figcraft` | `storytold/figcraft` | 0 | 9 | 落后 | — |
| `tzhazuma/filmcraft` | `storytold/filmcraft` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/gridcraft` | `storytold/gridcraft` | 0 | 19 | 落后 | — |
| `tzhazuma/lightcraft` | `storytold/lightcraft` | 0 | 321 | 落后 | — |
| `tzhazuma/pdfcraft` | `storytold/pdfcraft` | 0 | 206 | 落后 | — |
| `tzhazuma/photocraft` | `storytold/photocraft` | 0 | 1713 | 落后 | — |
| `tzhazuma/soundcraft` | `storytold/soundcraft` | 0 | 310 | 落后 | — |
| `tzhazuma/termux-packages` | `termux/termux-packages` | 0 | 30 | 落后 | — |
| `tzhazuma/termux-tools` | `termux/termux-tools` | 0 | 0 | ✅ 已同步 | — |
| `tzhazuma/vectorcraft` | `storytold/vectorcraft` | 0 | 3542 | 落后 | — |
| `tzhazuma/wordcraft` | `storytold/wordcraft` | 0 | 371 | 落后 | — |
