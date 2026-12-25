// One entry per shipped APK. arm64-v8a native cross-compiles.
window.APPS = [
  {
    "id": "freecad",
    "name": "FreeCAD",
    "cat": "pro",
    "tag": "CAD",
    "desc": "参数化 3D 建模，Qt 6.8 图形界面：草图、Part、Mesh、Draft 等工作台与 Python 控制台。上游 26.3 在 GitHub Actions 交叉编译，minSdk 31，未做真机运行测试。",
    "size": "480 MB",
    "version": "26.3",
    "release": "https://github.com/tzhazuma/freecad-android/releases/tag/v26.3-android"
  },
  {
    "id": "blender",
    "name": "Blender",
    "cat": "pro",
    "tag": "3D",
    "desc": "Blender 5.3 alpha 原生运行：3D 视口、大纲、属性、时间线全部渲染，支持打开与保存 .blend。",
    "size": "293 MB",
    "version": "5.3.0-alpha",
    "release": "https://github.com/tzhazuma/blender-android/releases/tag/v5.3.0-alpha-android-2ca6aa7b28"
  },
  {
    "id": "octave",
    "name": "GNU Octave",
    "cat": "pro",
    "tag": "科学计算",
    "desc": "GNU Octave 11.3.0 Qt 6 图形界面：Command Window、File Browser、Workspace、Command History、Documentation 与 gl4es OpenGL 绘图。本可复现 CI 构建未启用 QScintilla（内置编辑器为纯文本编辑、无语法高亮），也未开启 HDF5/SuiteSparse 等可选依赖；未做真机运行测试。",
    "size": "197 MB",
    "version": "11.3.0",
    "release": "https://github.com/tzhazuma/octave-android/releases/tag/v11.3.0-android"
  },
  {
    "id": "vscode",
    "name": "VS Code",
    "cat": "dev",
    "tag": "编辑器",
    "desc": "VS Code / code-server 4.151.0 原生运行：完整工作台、真 PTY 终端、Open VSX 扩展市场。自带 proot + Ubuntu 26.04 rootfs 与工具链（python / clang / go / rust / java / git / ssh / adb），含 touch-select 长按选择修复；已对齐上游 4.151.0 并在 CI 构建校验",
    "size": "310 MB",
    "version": "4.151.0",
    "release": "https://github.com/tzhazuma/vscode-android/releases/tag/v4.151.0-android"
  },
  {
    "id": "dsh",
    "name": "DeepSeek Harness",
    "cat": "dev",
    "tag": "AI 终端",
    "desc": "DeepSeek Harness 原生 Android 客户端：完整 agent 会话与工具系统。自带 Termux 用户态与 proot + Ubuntu rootfs，无需外部 Termux；内置工具链含 python / clang / go / rust / java / git / ssh / adb。对齐上游 @deepseek-ai/dsh 0.3.0-rc.4",
    "size": "243 MB",
    "version": "0.3.0-rc.4",
    "release": "https://github.com/tzhazuma/dsh-android/releases/tag/v0.3.0-rc.4"
  },
  {
    "id": "solidcraft",
    "name": "SolidCraft",
    "cat": "art",
    "tag": "参数化 CAD",
    "desc": "社区应用：参数化实体建模。草图约束、拉伸/旋转/抽壳/圆角、特征树与时间线，STEP / IGES / 3MF / STL / OBJ 导入导出，3D 视口带视图立方体。",
    "size": "339 MB",
    "version": "0.70.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "mailcraft",
    "name": "MailCraft",
    "cat": "art",
    "tag": "邮件",
    "desc": "社区应用：邮件、日历、联系人与待办。文件夹／收件箱／阅读三栏，会话、规则、查询语言搜索，HTML 邮件不执行任何内容；IMAP 与 SMTP 收发（含 Microsoft 365 走 IMAP + OAuth 登录）。",
    "size": "76 MB",
    "version": "0.18.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "artcraftlauncher",
    "name": "ArtCraft Launcher",
    "cat": "art",
    "tag": "启动器",
    "desc": "Craft 系列应用的统一入口：扫描已安装的应用、直接启动，未安装的跳转到下载页。它本身不做创作，是把这一套串起来的那一层。",
    "size": "37 MB",
    "version": "0.21.1",
    "release": "https://github.com/tzhazuma/craft-launcher-android/releases/tag/v0.21.1"
  },
  {
    "id": "vectorcraft",
    "name": "VectorCraft",
    "cat": "art",
    "tag": "矢量",
    "desc": "桌面级矢量编辑器：贝塞尔与节点编辑、图层、渐变、路径效果、PDF/SVG 导出。",
    "size": "323 MB",
    "version": "0.27.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "figcraft",
    "name": "FigCraft",
    "cat": "art",
    "tag": "界面设计",
    "desc": "界面与图标设计：画板、组件、约束布局，适合做 App 稿与设计系统。",
    "size": "101 MB",
    "version": "0.21.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "designcraft",
    "name": "DesignCraft",
    "cat": "art",
    "tag": "排版设计",
    "desc": "多画板排版与印刷设计，支持出血、色彩配置与 PDF 输出。",
    "size": "165 MB",
    "version": "0.23.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "deckcraft",
    "name": "DeckCraft",
    "cat": "art",
    "tag": "演示",
    "desc": "演示文稿编辑：主题模板、母版、逐页排版，可导出与放映。",
    "size": "58 MB",
    "version": "0.20.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "cadcraft",
    "name": "CADCraft",
    "cat": "art",
    "tag": "CAD",
    "desc": "二维工程制图：精确捕捉、尺寸标注、图层与线型，输出 DXF。",
    "size": "66 MB",
    "version": "0.22.1",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "wordcraft",
    "name": "WordCraft",
    "cat": "art",
    "tag": "文档",
    "desc": "富文本与长文档写作：样式、目录、脚注，支持导出 DOCX / PDF。",
    "size": "172 MB",
    "version": "0.21.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "gridcraft",
    "name": "GridCraft",
    "cat": "art",
    "tag": "表格",
    "desc": "电子表格：公式引擎、单元格格式、图表与 CSV 互导。原生 arm64 Android 移植，已对齐上游 v0.20.0 并在 Linux CI 交叉编译验证（首页链接指向独立移植仓库的最新构建）。",
    "size": "55 MB",
    "version": "0.20.0",
    "release": "https://github.com/tzhazuma/gridcraft-android/releases/tag/v0.20.0"
  },
  {
    "id": "soundcraft",
    "name": "SoundCraft",
    "cat": "art",
    "tag": "音频",
    "desc": "多轨音频编辑：波形剪辑、淡入淡出、混音导出。",
    "size": "47 MB",
    "version": "0.21.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "filmcraft",
    "name": "FilmCraft",
    "cat": "art",
    "tag": "视频",
    "desc": "视频剪辑：时间线、片段裁剪、转场与字幕。",
    "size": "70 MB",
    "version": "0.21.1",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "lightcraft",
    "name": "LightCraft",
    "cat": "art",
    "tag": "修图",
    "desc": "照片调色：曲线、色阶、HSL、局部调整，支持 RAW 流程。",
    "size": "94 MB",
    "version": "0.23.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "photocraft",
    "name": "PhotoCraft",
    "cat": "art",
    "tag": "照片",
    "desc": "图层式图像处理：选区、蒙版、混合模式与滤镜。",
    "size": "202 MB",
    "version": "0.24.6",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "effectcraft",
    "name": "EffectCraft",
    "cat": "art",
    "tag": "特效",
    "desc": "节点式合成与特效：图层树、关键帧动画、粒子与光效。",
    "size": "116 MB",
    "version": "0.27.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "printcraft",
    "name": "PrintCraft",
    "cat": "art",
    "tag": "PDF",
    "desc": "PDF 阅读与编辑：页面组织、注释、表单与导出。",
    "size": "145 MB",
    "version": "0.23.2",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.22"
  },
  {
    "id": "logisim",
    "name": "Logisim Evolution",
    "cat": "dev",
    "tag": "数字电路",
    "desc": "Logisim Evolution 原生移动端移植：触控电路编辑、四态信号仿真、.circ 工程读写与系统文件选择器。本链接为 Linux 工具链重编译构建（源码版本 1.0.0），行为参考基线见仓库文档。",
    "size": "3.9 MB",
    "version": "1.0.0",
    "release": "https://github.com/tzhazuma/logisim-evolution-mobile/releases/tag/v1.0.0-r2"
  },
  {
    "id": "notecraft",
    "name": "NoteCraft",
    "cat": "art",
    "tag": "笔记",
    "desc": "开源 OneNote 风格笔记应用，纯 Rust 编写，笔记以普通文件夹与文件存于本机，支持手写绘图与多语言。使用上游官方 android 原生工程交叉编译（上游 v0.0.42）",
    "size": "132 MB",
    "version": "0.0.42",
    "release": "https://github.com/tzhazuma/notecraft-android/releases/tag/v0.0.42"
  },
  {
    "id": "anicraft",
    "name": "AniCraft",
    "cat": "art",
    "tag": "2D 动画",
    "desc": "上游 AniCraft egui 动画界面通过 eframe/wgpu GameActivity 原生编译（对齐 v0.3.0 commit e2e8a68d，与鸿蒙同源）。注意：当前为 CPU 渲染档，GPU 加速档与音频输出关闭，文件选择对话框暂回取消；未做真机实测。",
    "size": "45 MB",
    "version": "0.3.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "texturecraft",
    "name": "TextureCraft",
    "cat": "art",
    "tag": "纹理绘制",
    "desc": "上游 TextureCraft 纹理/材质绘制桌面引擎与 egui UI 原生 Android 移植（v0.7.4 commit a9bcffc9，与鸿蒙同 commit）。文件对话框使用占位桩，跨应用剪贴板与更新检查未接入；未做真机实测。",
    "size": "76 MB",
    "version": "0.7.4",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "materialcraft",
    "name": "MaterialCraft",
    "cat": "art",
    "tag": "材质节点",
    "desc": "上游 MaterialCraft 材质编辑界面原生 Android 交叉编译（v0.5.0 commit c913d46d，与鸿蒙同源基线）。文件对话框使用占位桩，跨应用剪贴板已打补丁适配；未做真机实测。",
    "size": "102 MB",
    "version": "0.5.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "craft-anything",
    "name": "Craft Anything",
    "cat": "art",
    "tag": "应用生成",
    "desc": "上游 Craft Anything 桌面 UI 原生打包进 Android GameActivity（v0.7.0 commit 147ae6fe，与鸿蒙同 commit）。AI/云端生成等桌面宿主能力以包内构建配置为准；未做真机实测。",
    "size": "49 MB",
    "version": "0.7.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "stencilcraft",
    "name": "StencilCraft",
    "cat": "art",
    "tag": "模板刀模",
    "desc": "上游 StencilCraft 模板/刀模设计界面原生编译 APK（v0.1.1 commit 11e40181，与鸿蒙同源 commit）。桌面布局未针对小屏重排，文件对话框为占位桩；未做真机实测。",
    "size": "137 MB",
    "version": "0.1.1",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "loopcraft",
    "name": "LoopCraft",
    "cat": "art",
    "tag": "音乐循环",
    "desc": "上游早期 LoopCraft 音序/循环界面（无正式 tag，固定 main commit b8c44d83，与鸿蒙精确同 commit）。运行真实 LoopcraftApp 会话并适配 CJK 字体与触控尺寸；文件对话框为占位桩，音频设备真机行为未测。",
    "size": "77 MB",
    "version": "0.1.1",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  },
  {
    "id": "boxcraft",
    "name": "BoxCraft",
    "cat": "art",
    "tag": "场景/盒子",
    "desc": "上游早期 BoxCraft 桌面 ShellApp（无正式 tag，固定 main commit e6a3e069，与鸿蒙精确同 commit）经 eframe 适配层运行。文件对话框与剪贴板使用桩/补丁适配；未做真机实测。",
    "size": "49 MB",
    "version": "0.1.0",
    "release": "https://github.com/tzhazuma/artcraft-android/releases/tag/v2026.12.25-candidates"
  }
];
