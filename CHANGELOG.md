# 更新日志

本项目的所有重要变更将记录在此文件中。

## [1.6.0] - 2026-11-29

### 主题重做、命名统一与宽屏变体 (Redesign, Naming Unification & Widescreen)
- **全量统一规范命名（21 基础 + 15 宽屏 = 36 个主题文件）**：
  - 统一去除 `visonic-` 前缀并按 `<系列>-<名称>.css` 规则整理归类：`egoism-*`（6 款）、`glass-*`（2 款）、`master-*`（6 款）、`streamer-*`（7 款），满足 Typora 小写 ASCII 命名规范并实现菜单自动分系列聚组。
  - 更新 `install.sh`、`一键安装主题.bat`、`README.md` 与 `tests/test_distribution.py` 默认主题桥接为 `streamer-nebula.css`。
- **彻底重做 `master-aurora.css`（原 `spatial-aurora.css`）**：
  - 全新「北境极光 × visionOS 极简琉璃」视觉设计：顶部柔和天幕极光柔光与深邃 `#070b12` 底色，移除冗余外框标题与 HUD 装饰，改用流光文字渐变 + 极细极光下划线、visionOS 半透明磨砂引用与表格卡片、青碧/天蓝代码语法高亮及完整 UI 控件适配。
- **彻底重构 `streamer-indigo.css` 配色（告别与 Nebula 紫调重复）**：
  - 全面替换为「曜金深海（Abyssal Teal & Liquid Gold）」配色体系：深海墨蓝底色（`#071015`）搭配流金主色（`#f5b942`）与碧青副色（`#14b8a6` / `#2dd4bf`），形成鲜明的深海青金撞色辨识度。
- **新增 15 款 `*-wide.css` 宽屏无边框版主题**：
  - 为除原生全宽的 Egoism 外的全部 15 款主题（`master-*`、`streamer-*`、`glass-*`）提供通过 `@import` 零冗余继承的 `-wide.css` 宽屏变体，取消正文窄栏限制以充分利用宽屏空间。
- **一键安装脚本平滑升级**：
  - 更新 `install.sh` 与 `一键安装主题.bat`，在安装前自动清理 v1.6.0 前的 21 个旧命名 CSS 与 2 个废弃字体文件（完整保留用户的其他第三方主题）。

## [1.5.2] - 2026-11-29

### 修复与样式 / 动画优化 (Theme Audit & Polish)
- **Masterpiece 典藏系列（6 款）**：
  - 移除 `cyberpunk-neon`、`kyoto-paper`、`spatial-aurora`、`synthwave-retro` 中 `content { left: 0; width: 100% }` 导致的侧边栏遮挡正文缺陷。
  - 为 `cyberpunk-neon` 与 `synthwave-retro` 补全 `Space Grotesk` 本地 `@font-face` 声明；为 `spatial-aurora` 标题字体栈首位置入 `Syne`。
  - 将全部 6 款主题 `h2`/`h3` 的 `display: flex` 改为常规块流排版，修复多行标题与行内格式断行错位。
  - 修复 `kyoto-paper` 与 `spatial-aurora` 引用块左引号与首字重叠问题；统一禁用复选框原生外观并补全 `.md-task-list-item` 与完成态样式。
  - 为全部 6 款主题的暗色代码块补全高对比光标（`.CodeMirror-cursor`）、选区、行号槽及 `obsidian-gold`/`pure-cobalt` 专属语法高亮，并修复导出 HTML `<pre><code>` 误套行内代码样式的问题。
  - 补全 Typora 顶栏、侧边栏、搜索框、右键菜单与弹窗 UI 适配，并将固定背景层迁移至 `body::before` 消除滚动重绘；新增克制微动效、`prefers-reduced-motion` 无障碍支持与打印/导出 PDF 浅色优化。
- **Streamer 流光系列（7 款）**：
  - 修复 `ember`、`frost`、`matrix`、`sakura`、`sunset`、`indigo` 尾部拷贝自 Nebula 的紫色硬编码 UI 补丁（改为各自配色），修复浅色主题 `sakura`/`sunset` 的 `.md-diagram-panel` 深灰底色与 `mark:hover` 白字不可读问题。
  - 修复 `#write h2` 动画导致标题文本周期性变暗及无 `max-width: 100%` 溢出问题；移除 `h4`/`h5` 的 `display: flex`、`.md-focus` 编辑抖动及斜体 `-webkit-text-stroke` 中文锯齿，修复 `strong:hover` 光扫尺寸与 `.md-fencescode` 拼写缺陷，合并重复的 `@media print` 并清理全部未使用的 `@keyframes`。
  - 针对 `visonic-streamer-indigo.css`：补全 Typora 标准根变量、修复源码模式选择器 `#typora-source`、移除浅色系统下误触发的半残浅色覆盖规则与覆盖 H1 动画的 `fadeInUp`，将闲置全屏重绘与胶囊动画优化为仅在合成层/悬停时触发。
- **Glass 液态玻璃系列（2 款）**：
  - 修正 CSS 级联顺序，将 UI 打磨与 YAML 留白规则移至 `@supports`、`prefers-reduced-transparency` 与 `@media print` 之前，确保降级与打印模式下玻璃面板完整回退为实色。
  - 将背景渐变迁移至 `body::before` 消除 `background-attachment: fixed` 滚动重绘；修复 `h3.md-focus` 抖动、`h4`/`h5` 弹性布局与行内代码排除选择器缺陷，清理未使用的 `@keyframes`。
- **Egoism 液态光影系列（6 款）**：
  - 移除 `#write::before` 的全屏 `filter: blur(40px)` 改为纯 GPU `translate3d` 位移，大幅降低长文档滚动与待机功耗。
  - 修复 `Enhanced Polish` 中冲突的大纲高亮与 `.md-diagram-panel` 硬编码灰底，修复 `:not(.md-fences code)` 选择器并补全 `.task-list-item` 复选框支持，将 `@media print` 与 `@media (prefers-reduced-motion: reduce)` 移至末尾以确保生效。
- **自动化测试**：在 `tests/test_distribution.py` 新增 CSS 语法完整性、无障碍与各系列规范回归测试。

## [1.5.1] - 2026-11-12

### 优化与整理 (Documentation & Asset Polish)
- **文档全面对齐最新版本**：
  - 更新 `README.md` 中 Obsidian Gold（黑曜金境，`obsidian-gold.css`）风格理念与配套字体描述，彻底清理 1.4.0 遗存的旧版古典衬线（Cinzel Decorative）与黑曜帝廷过时文案。
  - 完善 FAQ 中关于亮色/暗色主题分类，补充 Pure Cobalt 浅色极简明亮风及深色主题全矩阵。
  - 规范 Masterpiece 章节标题及目录树中各主题定位与排版字体说明。
- **字体依赖补全与冗余资产清理**：
  - 为 `obsidian-gold.css` 与 `pure-cobalt.css` 补齐 `@font-face` 相对路径声明，确保在未安装系统字体的设备上完美离线加载 `custom-fonts/` 专属代码字体。
  - 为全量 6 款 Masterpiece 典藏主题引入 `JetBrainsMono-Bold.ttf`（粗体代码字体）字重映射。
  - 移除 `custom-fonts/` 中因历史重构废弃且未被任何主题引用的冗余字体（`CinzelDecorative-Bold.ttf`、`ShareTechMono.ttf`），实现字体资源 100% 引用且包体精简。

## [1.5.0] - 2026-10-25

### 新增 (Added)
- **全新 Masterpiece 典藏主题：Pure Cobalt（纯粹钴蓝，`pure-cobalt.css`）**：参考现代极简前沿设计语言，以纯粹无暇白底（`#ffffff`）、深夜极浓墨黑文本（`#111318`）与标志性皇家钴蓝（`#4d6bfe`）构建，支持超椭圆微浮卡片、居中独立胶囊徽标与高对比暗色代码块。
- 主题全家桶总数扩充至 **21 款**（15 款经典 Visonic + 6 款 Masterpiece 典藏）。

### 优化与重构 (Improved & Refactored)
- **全面重构 Obsidian Gold（黑曜金境，`obsidian-gold.css`）**：彻底剔除原有杂乱的古典衬线字体与厚重土金渐变，改用现代苹果系 SF Pro / 现代无衬线字体，配以低调哑光黑曜岩卡片与洗练香槟金点缀。
- **YAML Front Matter 元数据标签间距调优**：将全部主题的元数据块顶部留白扩大至 56px 并优化行高至 1.85，彻底消除右上角悬浮徽标与正文首行文字贴紧拥挤的问题。

### 修复 (Fixed)
- **Visonic Egoism 系列折叠与标题遮挡 Bug**：修复全部 6 款 Egoism 主题（Fancy, Geek, Hope, Joint, Solaris, Thinking）由于强制设置固定高度 50px 与旧式封面定位导致 YAML 被截断并与后方 H1 标题重叠覆盖的渲染缺陷。

## [1.4.0] - 2026-10-24

### 新增 Masterpiece · 典藏大师系列主题
- **5 款全新 Masterpiece 典藏主题**：专为沉浸式专业创作与现代审美打造，融合前沿视觉流派与高品质西文排版：
  - `cyberpunk-neon.css`（赛博极客 · 荒坂机能霓虹）：未来科技感、高对比黑黄/霓虹青荧光配色，配属 Audiowide、Orbitron 与 JetBrains Mono 本地字体。
  - `kyoto-paper.css`（京都纸镜 · 和风禅茶与云烟素砚）：日式和纸温润质感、茶墨内敛风与静谧典雅排版，配属 Cormorant Garamond 与 JetBrains Mono。
  - `obsidian-gold.css`（黑曜帝廷 · 典藏黑金与古法金箔）：奢华暗黑鎏金质感、金箔描边光晕与古典黑曜层次，配属 Cinzel Decorative 与 Cormorant Garamond。
  - `spatial-aurora.css`（空间极光 · VisionOS 琉璃）：空间计算琉璃拟态、高斯模糊悬浮层级与动态极光柔光渐变，配属 Syne、Space Grotesk 与 JetBrains Mono。
  - `synthwave-retro.css`（合成浪潮 · 1984 迈阿密日落霓虹）：复古蒸汽波/合成器浪潮粉紫夕阳渐变与网格光栅风，配属 Righteous、Audiowide 与 JetBrains Mono。
- **配套 custom-fonts 专属字体集**：收录 11 款精选西文排版与代码字体（.ttf），通过 CSS `@font-face` 相对路径直接加载，纯本地渲染，无需联网亦无需在操作系统中全局安装。

### 体验升级与 Typora 1.14.10+ 深度打磨
- **全量同步更新 15 款经典 Visonic 主题**：全面适配 Typora 1.14.10+ 无边框模式与 macOS / Windows 现代 Unibody 顶栏融合标准，消除顶栏与正文区域硬色差与分割边框。
- **Liquid Pro 极简液态光影标准**：优化全局渐变阻尼与光影过渡曲线，采用柔和高斯光晕散射，减轻长时间写作与代码阅读的视觉眩晕。

### 安装脚本与工程自动化
- **全平台一键安装支持**：Windows 脚本（`一键安装主题.bat`）与 macOS / Linux 脚本（`install.sh`）全面支持 20 款主题与两套字体资产库（`visonic-fonts/` 与 `custom-fonts/`）的自动化检测、备份与静默部署。
- **自动化测试全覆盖**：更新测试套件与持续集成，全量校验 20 款主题的本地文件引用、字体依赖链路与目录结构完整性。

### 文档更新
- **README.md**：更新主题矩阵至 20 款，新增 Masterpiece 典藏专章、custom-fonts 字体集说明及 Typora 1.14.10+ 现代视觉特性。

## [1.3.2] - 2026-09-22

### 安装脚本与工程优化
- **Windows 一键安装脚本**（`一键安装主题.bat`）：
  - 动态适配全量 15 款主题文件（含 Glass Glacier / Obsidian 玻璃系列），修复原先固定检测 13 个主题的校验逻辑。
  - 备份时间戳生成改用 PowerShell 标准化日期，彻底消除多语言区域环境下日期字符截断导致的路径异常。
  - 新增 Typora 运行态检测与平滑关闭逻辑，防止主题与字体安装时因文件被占用导致复制失败。
  - 补充中英双语模式选择与状态提示，保持全平台终端下的清晰可读性。
- **macOS / Linux 一键安装**：新增跨平台 Shell 安装脚本 `install.sh`，自动探测系统环境下的 Typora 主题目录、部署字体依赖并配置默认流光桥接。
- **文档完善**：README 补全 macOS / Linux 一键安装指南，目录结构新增 `install.sh`。

## [1.3.1] - 2026-09-12

### Glass 系列细节打磨
- **键盘可达性**：链接与任务勾选框新增 `:focus-visible` 玻璃光环，Tab 导航全程可见；未勾选任务框新增悬停高亮提示。
- **查找替换面板**（`#md-searchpanel`）纳入导航级玻璃分级，输入框同步玻璃化。
- **补齐交互态**：引用块聚焦态（`md-focus`）标记点亮、YAML META 标签悬停光晕强化、H2 悬停时光扫加速反馈。
- **修正**：Obsidian 打印变量中 `--glass-highlight: none` 在复合 `box-shadow` 中不合法的问题；Glacier 打印补 META 面板转实色规则。
- 主题版本号升至 1.1。

## [1.3.0] - 2026-09-12

### 新增
- **Glass · 液态玻璃系列（2 款全新主题）**，参考 macOS 26 Liquid Glass 的 Web CSS 材质表达：
  - `visonic-glass-glacier.css`（Glacier 冰川 · 白色系）：晨雾白净，左暖杏 / 右冷蓝低频环境光，主操作蓝 #2868D8
  - `visonic-glass-obsidian.css`（Obsidian 黑曜 · 黑色系）：黑曜暗夜，深蓝 / 暗紫环境光，代码字符串用暖杏色呼应
- **五层材质体系**：环境光、半透明填充、高光描边（inset 顶部高光）、背景模糊（`backdrop-filter: blur(24px) saturate(130%)`）、层级柔影；玻璃按标题条 / 引用块 / 代码块 / 表格 / TOC / 提示面板分级，不玻璃叠玻璃，文字始终不透明
- **完整降级链**：不支持 `backdrop-filter` 时回退实色、`prefers-reduced-transparency` 提高覆盖、`prefers-contrast: more` 加强边界、`prefers-reduced-motion` 关闭动画、打印 / 导出 PDF 转浅色实色输出

### 文档
- README 主题总数更新为 15 款，新增 Glass 系列介绍与目录结构。

## [1.2.0] - 2026-09-11

### 修复
- **Solaris 主题**：补上缺失的 `fs-dyn` 字体包导入（DingTalk JinBuTi / Smiley Sans / D-DIN），此前 Solaris 是 Egoism 系列中唯一未加载字体包的主题，导致特殊字体不生效。

### 新增
- **Streamer 全系列（7 款）**：支持系统"减少动态效果"（`prefers-reduced-motion`），开启后自动关闭所有动画与过渡，照顾运动敏感用户；此前仅 Indigo 支持。
- **Streamer 全系列（7 款）**：打印 / 导出 PDF 时冻结所有动画与过渡，避免文档中出现动画中间帧。

### 文档
- README 新增版本 / 许可 / 平台徽章，补全 macOS、Linux 手动安装路径，新增常见问题（FAQ）章节。
- 新增本更新日志文件。

### 主题版本号
- Streamer 系列：Ember / Frost / Nebula / Sakura / Sunset 升至 1.1，Matrix 升至 2.1。

## [1.1.1] - 2026-07-10

- 新增 Typora 主题安装模式（清空替换 / 保留新增）。
- 修复 Windows 中文批处理脚本的编码兼容问题。
- 提供完整主题包 ZIP，可直接下载解压使用。

## [1.1.0] - 2026-05-22

- 新增 Windows 中文一键安装脚本 `一键安装主题.bat`。
- README 增加一键安装说明，并修正手动安装路径描述。
- Egoism 系列样式微调：禁用代码块外层旋转光边框，提升阅读舒适度。

## [1.0.0] - 2026-05-17

- 首次发布：13 款 Typora 霓虹动画主题。
- Egoism 系列（液态光影）6 款：Fancy / Geek / Hope / Joint / Solaris / Thinking，21+ 动画效果。
- Streamer 系列（流光霓虹）7 款：Matrix / Nebula / Ember / Frost / Indigo / Sakura / Sunset，12~30 动画效果。
