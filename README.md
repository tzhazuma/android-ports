# Android Ports

Android 桌面级应用原生移植集合的主页与上游跟踪中心。

- **项目主页（GitHub Pages）**：<https://tzhazuma.github.io/android-ports/>
- **应用清单**：`assets/apps.js`（主页卡片的数据源，发布 Release 链接都指向对应仓库的 GitHub Releases）

## 已跟踪的移植仓库

主页上的已发布应用对应的源码仓库，外加通过本仓库关联发现并纳入跟踪的仓库：

- `tzhazuma/homebrew-py` — Homebrew 核心功能的 Python 重实现（跟踪 `Homebrew/brew`、`Homebrew/homebrew-core`；仓库内另有每周 `track-upstream.yml`）
- `tzhazuma/freecad-android` — FreeCAD Android 移植
- `tzhazuma/blender-android` — Blender Android 移植
- `tzhazuma/octave-android` — GNU Octave Android 移植
- `tzhazuma/vscode-android` — VS Code / code-server Android 移植
- `tzhazuma/dsh-android` — DeepSeek Harness Android 移植
- `tzhazuma/artcraft-android` — ArtCraft 16 个 Craft 应用统一 Android 移植仓库（主页 16 张 ArtCraft 卡片的 Release 来源）
- `tzhazuma/artcraft-mobile-port` — ArtCraft 移动端移植笔记、实验代码与补丁
- `tzhazuma/craft-launcher-android` — 独立 ArtCraft Launcher Android 移植
- `tzhazuma/gridcraft-android` — 独立 GridCraft Android 移植
- `tzhazuma/notecraft-android` — NoteCraft 社区笔记应用 Android 移植构建（上游官方 `android/` 原生工程交叉编译，含持久签名密钥）
- `tzhazuma/logisim-evolution-mobile` — Logisim Evolution Android / HarmonyOS 移植（原清单未列入，已纳入跟踪）
- `tzhazuma/termux-relocated-fixes` — 供 `vscode-android` / `dsh-android` 使用的 Termux 重定位 prefix 修复（配套仓库，已纳入跟踪）

## 定期上游跟踪

- 工作流：`.github/workflows/upstream-track.yml`
  - **定时**：每天 `02:17 UTC`（北京时间 `10:17`）运行，也可在 Actions 页面手动 `workflow_dispatch` 触发。
  - 纯 Python 标准库脚本：`scripts/track_upstream.py`，配置清单：`upstream-manifest.json`。
- 跟踪内容：
  - 上述所有移植仓库对应的上游 Release、分支 HEAD、Cargo 版本、npm 包版本（`@deepseek-ai/dsh`）与 GNU Octave FTP 最新 tarball 版本。
  - `https://getartcraft.com/launcher-catalog.toml` 官方在线目录中的全部官方与社区应用（包括后续新加入目录的应用），自动比对哪些已有 Android 移植、哪些还是未移植的新候选。
  - `tzhazuma` 名下与上述上游对应的 GitHub fork 的 `ahead_by` / `behind_by`。
- 输出（均公开可读，不刷通知）：
  - `.upstream-state.json`：上次跟踪状态快照（仅在抓取成功时更新对应键）。
  - `upstream-report.md`：人类可读的完整报告（每次运行随工作流提交）。
  - GitHub Issue：带 `upstream-tracking` 标签的固定单个 Issue（标题 `[Upstream] 定时上游跟踪报告`），每次原地更新正文，不每日新建 Issue。
- **fork 自动快进**：Actions 默认只检查不跨仓库推送（`GITHUB_TOKEN` 仅授权当前仓库，且普通 OAuth token 缺少 `workflow` scope 时无法推送含 `.github/workflows` 改动的同步）。如需手动触发时尝试纯 fork（`ahead_by=0`）快进，可配置 `UPSTREAM_SYNC_TOKEN` secret（需 `repo` 与 `workflow` scope）并在手动运行时勾选 `sync_forks`。永远不强推含本地提交的 fork。
