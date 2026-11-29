# Visonic Themes for Typora

> Visonic 主题系列 — 一套为 Typora 打造的霓虹动画与艺术排版主题全家桶，包含 **21 款基础主题 + 15 款宽屏版（共 36 个主题文件）**，覆盖 Master / Egoism / Streamer / Glass 四大系列与全天候写作、代码记录、宽屏多栏浏览场景。

![Release](https://img.shields.io/github/v/release/YXX168/Visonic-Themes?label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC)
![License](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-MIT-green)
![Themes](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98-21%20%E6%AC%BE%20%2B%2015%20%E5%AE%BD%E5%B1%8F%E7%89%88-8b5cf6)
![Platform](https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-Windows%20%7C%20macOS%20%7C%20Linux-blue)

## 统一命名与宽屏说明

- **统一 `<系列>-<名称>.css` 规范**：所有主题统一去除冗余前缀，按 `master-*`、`egoism-*`、`streamer-*`、`glass-*` 归类，在 Typora 主题菜单中自动聚组排列（例如 `Master Aurora`、`Streamer Indigo`）。
- **为什么不使用中文文件名**：Typora 官方规范强制要求主题 CSS 文件名只能包含小写英文字母、数字与连字符（`^[a-z0-9-]+\.css$`），包含中文或大写字母会导致 Typora 无法识别或加载失败，因此文件名统一采用简洁的英文 `<系列>-<名称>.css`，并在文档与菜单中对应中文说明。
- **宽屏无边框版（`*-wide.css`）**：Egoism 系列原生即为全宽排版；其余 15 款主题（Master / Streamer / Glass）均额外提供对应 `*-wide.css` 宽屏变体，通过 `@import` 零冗余继承原主题样式并取消窄栏限制，适合宽屏显示器或超大表格 / 代码阅览。

## 系列总览

### Master · 典藏大师系列（6 款 + 6 款宽屏）

> 融合现代前沿视觉风格与高品质西文排版字体，专为沉浸式专业创作设计，配属 `custom-fonts/` 本地专属字体集。

| 主题名称 | 基础版 CSS | 宽屏版 CSS | 风格理念 | 配套专属字体 | 核心视觉特色 |
|----------|------------|------------|----------|--------------|--------------|
| Master Aurora（北境极光） | `master-aurora.css` | `master-aurora-wide.css` | 北境极光 · visionOS 极简琉璃 | Syne / Space Grotesk / JetBrains Mono | 深空极光天幕柔光、克制无边框标题排版、细腻磨砂引用/表格卡片与极光绿青代码高亮 |
| Master Cobalt（纯粹钴蓝） | `master-cobalt.css` | `master-cobalt-wide.css` | 纯粹钴蓝 · 极简未来工作台 | JetBrains Mono / SF Pro | 纯净极简白底、标志性皇家钴蓝点缀、居中胶囊徽标与高质感暗黑代码块 |
| Master Cyberpunk（赛博极客） | `master-cyberpunk.css` | `master-cyberpunk-wide.css` | 赛博极客 · 荒坂机能霓虹 | Audiowide / Orbitron / Space Grotesk / JetBrains Mono | 未来科技感、高对比黑黄与霓虹青荧光配色、HUD 刻度与机能切角 |
| Master Kyoto（京都纸镜） | `master-kyoto.css` | `master-kyoto-wide.css` | 京都纸镜 · 和风禅茶与云烟素砚 | Cormorant Garamond / JetBrains Mono | 日式和纸温润质感、茶墨内敛风、静谧典雅排版与纸张肌理沉浸感 |
| Master Obsidian（黑曜金境） | `master-obsidian.css` | `master-obsidian-wide.css` | 黑曜金境 · 奢华极简主义 | SF Pro / JetBrains Mono | 沉浸式暗黑黑曜岩底色、精密腕表级香槟金点缀、哑光质感卡片 |
| Master Synthwave（合成浪潮） | `master-synthwave.css` | `master-synthwave-wide.css` | 合成浪潮 · 1984 迈阿密日落霓虹 | Righteous / Audiowide / Space Grotesk / JetBrains Mono | 复古蒸汽波、1984 迈阿密日落紫粉金渐变、网格光栅与复古打字机感 |

### Egoism · 液态光影（6 款，原生全宽排版）

| 主题名称 | CSS 文件 | 风格 | 色调 | 预览 |
|----------|----------|------|------|------|
| Egoism Fancy（暖焰流光） | `egoism-fancy.css` | 暖焰流光 | 暖橙 | ![Fancy](images/egoism-fancy.png) |
| Egoism Geek（炽热朋克） | `egoism-geek.css` | 炽热朋克 | 蜜桃粉 | ![Geek](images/egoism-geek.png) |
| Egoism Hope（希望之光） | `egoism-hope.css` | 希望之光 | 靛蓝 | ![Hope](images/egoism-hope.png) |
| Egoism Joint（紫金交汇） | `egoism-joint.css` | 紫金交汇 | 紫金 | ![Joint](images/egoism-joint.png) |
| Egoism Solaris（日暮玫瑰） | `egoism-solaris.css` | 日暮玫瑰 | 玫红 | ![Solaris](images/egoism-solaris.png) |
| Egoism Thinking（思维之海） | `egoism-thinking.css` | 思维之海 | 青蓝 | ![Thinking](images/egoism-thinking.png) |

### Streamer · 流光系列（7 款 + 7 款宽屏）

| 主题名称 | 基础版 CSS | 宽屏版 CSS | 风格 | 色调 | 预览 |
|----------|------------|------------|------|------|------|
| Streamer Matrix（骇客矩阵） | `streamer-matrix.css` | `streamer-matrix-wide.css` | 赛博朋克 / 霓虹光效 | 暗色绿 | ![Matrix](images/streamer-matrix.png) |
| Streamer Nebula（深紫星云） | `streamer-nebula.css` | `streamer-nebula-wide.css` | 宇宙深空 / 星云紫光 | 暗色紫 | ![Nebula](images/streamer-nebula.png) |
| Streamer Ember（熔岩余烬） | `streamer-ember.css` | `streamer-ember-wide.css` | 熔岩暗夜 / 烈焰燃烧 | 暗色红 | ![Ember](images/streamer-ember.png) |
| Streamer Frost（极地冰霜） | `streamer-frost.css` | `streamer-frost-wide.css` | 极地冰川 / 冰霜之蓝 | 暗色蓝 | ![Frost](images/streamer-frost.png) |
| Streamer Indigo（曜金深海） | `streamer-indigo.css` | `streamer-indigo-wide.css` | 曜金深海 / 流金碧青 | 暗色深海青金 | ![Indigo](images/streamer-indigo.png) |
| Streamer Sakura（樱花飞舞） | `streamer-sakura.css` | `streamer-sakura-wide.css` | 樱花飞舞 / 可爱清新 | 亮色粉 | ![Sakura](images/streamer-sakura.png) |
| Streamer Sunset（落日余晖） | `streamer-sunset.css` | `streamer-sunset-wide.css` | 落日余晖 / 温暖治愈 | 亮色橙 | ![Sunset](images/streamer-sunset.png) |

### Glass · 液态玻璃（2 款 + 2 款宽屏）

> 参考 macOS 26 Liquid Glass 的 Web CSS 材质表达：环境光、半透明填充、高光描边、背景模糊、层级阴影五层材质，玻璃分级不叠层，文字始终不透明。

| 主题名称 | 基础版 CSS | 宽屏版 CSS | 风格 | 色调 |
|----------|------------|------------|------|------|
| Glass Glacier（冰川晨雾） | `glass-glacier.css` | `glass-glacier-wide.css` | 晨雾白净 / 暖杏冷蓝环境光 | 白色系 |
| Glass Obsidian（黑曜玻璃） | `glass-obsidian.css` | `glass-obsidian-wide.css` | 黑曜暗夜 / 深蓝暗紫环境光 | 黑色系 |

## 安装方法

### 一键安装

#### Windows 用户

1. 下载完整仓库或 Release 压缩包并解压。
2. 双击运行 `一键安装主题.bat`。
3. 根据提示选择安装方式：
   - `1`：清空并替换 Typora 主题目录（脚本会先自动备份原主题目录）。
   - `2`：保留现有主题，仅清理 v1.6.0 前旧命名主题并新增/覆盖全量 36 个主题文件（推荐）。
4. 重启 Typora。

#### macOS / Linux 用户

1. 下载仓库或 Release 压缩包并解压。
2. 打开终端进入解压目录，运行安装脚本：
```bash
bash install.sh
```
3. 重启 Typora。

脚本会自动清理 v1.6.0 前旧命名的本系列主题文件（不会误删您的其他自定义主题），随后复制 `themes/` 下的全量 36 个主题文件（21 款基础主题 + 15 款宽屏变体），并同步 `visonic-fonts/` 与 `custom-fonts/` 专属字体集到 Typora 主题目录。
Linux 遵循 `XDG_CONFIG_HOME`（未设置时使用 `~/.config`）。如需指定其他主题目录，可运行 `bash install.sh "/path/to/Typora/themes"`。缺少主题或字体目录的残缺安装包会在写入前中止。
同时会创建 `github.user.css` 默认主题桥接文件，让 Typora 在默认 GitHub 主题下也自动加载 `streamer-nebula.css`。如需恢复 Typora 原默认样式，删除主题目录中的 `github.user.css` 即可。

### 手动安装

#### 步骤 1：复制字体依赖（Egoism 系列与 Master 系列必须）

将 `visonic-fonts/` 与 `custom-fonts/` 两个文件夹完整复制到 Typora 主题目录下：

- **Windows**: `C:\Users\<用户名>\AppData\Roaming\Typora\themes\visonic-fonts\` 与 `...\themes\custom-fonts\`
- **macOS**: `/Users/<用户名>/Library/Application Support/abnerworks.Typora/themes/visonic-fonts/` 与 `.../themes/custom-fonts/`
- **Linux**: `~/.config/Typora/themes/visonic-fonts/` 与 `~/.config/Typora/themes/custom-fonts/`

#### 步骤 2：安装主题

将 `themes/` 目录下的 36 个 `*.css` 文件（21 款基础主题 + 15 款宽屏变体）复制到 Typora 主题目录：

- **Windows**: `C:\Users\<用户名>\AppData\Roaming\Typora\themes\`
- **macOS**: `/Users/<用户名>/Library/Application Support/abnerworks.Typora/themes/`
- **Linux**: `~/.config/Typora/themes/`

#### 步骤 3：重启 Typora

重启后在 `主题` 菜单中选择对应主题即可（后缀带 `Wide` 的即为宽屏无边框版）。

> **提示**:
> - `egoism-*.css` 需要 `visonic-fonts` 字体依赖才能正常渲染。
> - `master-*.css` 典藏主题依赖 `custom-fonts` 字体目录中的本地高清字体。
> - `streamer-*.css` 与 `glass-*.css` 为独立主题，无需额外依赖；`*-wide.css` 通过 `@import` 引用同目录下的基础主题，请勿单独删除基础版 `.css` 文件。

## 特性

### Typora 1.14.10+ 打磨与现代体验
- **Unibody 顶栏与背景毛玻璃平滑融合**：针对 Typora 1.14.10+ 无边框模式与 macOS / Windows 系统级标题栏进行了深度像素级调优，消除传统主题标题栏与正文区域的色彩断层与多余硬边框。
- **VLOOK Liquid Pro 防眩晕舒缓光影动画**：全面重构流光与渐变曲线，采用纯 GPU 合成变换替代全屏模糊重绘，保留灵动质感同时显著降低长时间阅读与写作时的视疲劳和功耗。

### Master 系列 — 典藏质感
- **六大顶级美学流派**：北境极光（`master-aurora.css`）、纯粹钴蓝（`master-cobalt.css`）、赛博机能（`master-cyberpunk.css`）、日式和纸禅茶（`master-kyoto.css`）、黑曜金境奢华极简（`master-obsidian.css`）、1984 迈阿密蒸汽波（`master-synthwave.css`）。
- **专属本地字体集（custom-fonts）**：集成 7 款精选现代西文及专业代码字体家族（JetBrains Mono, Cormorant Garamond, Audiowide, Orbitron, Righteous, Syne, Space Grotesk 共 9 款高品质字体文件），纯本地直读，无需系统安装即可渲染。

### Egoism 系列 — 液态光影
- **21+ 动画效果**：全局流动背景、四角流光、标题下划线光折射、代码块光泽、链接光轨、引用框扫描、分割线流光、任务脉冲等。
- **基于 VLOOK 架构**：完整继承 VLOOK 主题体系的字体、多语言、代码高亮，且原生自带全宽排版与昼夜模式自适应。

### Streamer 系列 — 流光霓虹
- **炫彩流光动效**：H1 流光扫过下划线、H2 霓虹灯条呼吸、H3 装饰动效、代码块顶部极光条、Shimmer 光扫等。
- **暗色 5 款 + 亮色 2 款**：`streamer-indigo.css` 采用「曜金深海（Abyssal Teal & Liquid Gold）」深海墨蓝与流金碧青撞色设计，与紫调的 `streamer-nebula.css` 彻底区分。
- **无障碍与打印友好**：全部主题支持系统"减少动态效果"（`prefers-reduced-motion`）自动关闭动画，打印/导出 PDF 时自动转浅色高可读版式并冻结动画。

### Glass 系列 — 液态玻璃
- **五层材质体系**：环境光、半透明填充、高光描边、背景模糊（`backdrop-filter: blur(24px) saturate(130%)`）、层级柔影。
- **玻璃分级与完整降级链**：不支持 `backdrop-filter` 时回退实色、`prefers-reduced-transparency` 提高覆盖、`prefers-contrast: more` 加强边界、`prefers-reduced-motion` 关闭动画、打印转浅色实色输出。

## 目录结构

```
Visonic-Themes/
├── LICENSE
├── README.md
├── CHANGELOG.md
├── 一键安装主题.bat                 # Windows 一键安装脚本
├── install.sh                       # macOS / Linux 一键安装脚本
├── themes/                         # 36 个主题文件（21 基础 + 15 宽屏）
│   ├── egoism-fancy.css
│   ├── egoism-geek.css
│   ├── egoism-hope.css
│   ├── egoism-joint.css
│   ├── egoism-solaris.css
│   ├── egoism-thinking.css
│   ├── glass-glacier.css
│   ├── glass-glacier-wide.css
│   ├── glass-obsidian.css
│   ├── glass-obsidian-wide.css
│   ├── master-aurora.css
│   ├── master-aurora-wide.css
│   ├── master-cobalt.css
│   ├── master-cobalt-wide.css
│   ├── master-cyberpunk.css
│   ├── master-cyberpunk-wide.css
│   ├── master-kyoto.css
│   ├── master-kyoto-wide.css
│   ├── master-obsidian.css
│   ├── master-obsidian-wide.css
│   ├── master-synthwave.css
│   ├── master-synthwave-wide.css
│   ├── streamer-ember.css
│   ├── streamer-ember-wide.css
│   ├── streamer-frost.css
│   ├── streamer-frost-wide.css
│   ├── streamer-indigo.css
│   ├── streamer-indigo-wide.css
│   ├── streamer-matrix.css
│   ├── streamer-matrix-wide.css
│   ├── streamer-nebula.css
│   ├── streamer-nebula-wide.css
│   ├── streamer-sakura.css
│   ├── streamer-sakura-wide.css
│   ├── streamer-sunset.css
│   └── streamer-sunset-wide.css
├── custom-fonts/                   # Master 系列专属排版字体集（9 款 TTF）
└── visonic-fonts/                  # 字体依赖（Egoism 系列需要）
    ├── github-io/
    ├── pages-dev/
    └── lang/
```

## 常见问题

**Q：如何卸载主题？**
删除 Typora 主题目录下的主题 `*.css` 文件、`custom-fonts/` 和 `visonic-fonts/` 文件夹即可；若使用过一键安装的默认主题桥接，再删除 `github.user.css` 恢复 Typora 原默认样式。

**Q：为什么主题菜单里不是中文名？**
Typora 的主题加载器强制要求主题 CSS 文件名只能由小写英文字母、数字和 `-` 组成（不允许中文或大写字母），菜单名称直接由文件名转换而来（例如 `master-aurora.css` 显示为 `Master Aurora`，`master-aurora-wide.css` 显示为 `Master Aurora Wide`）。如果使用中文文件名会导致 Typora 无法加载主题。

**Q：Master 典藏主题字体需要系统安装吗？**
不需要。Master 系列主题通过 CSS 的 `@font-face` 本地相对路径（`custom-fonts/`）加载字体，只要保证 `custom-fonts/` 文件夹放在 Typora 的 `themes/` 目录下即可，无需在系统字体册中全局安装。

**Q：Egoism 主题字体不生效？**
Egoism 系列的特殊字体（如 DingTalk JinBuTi、Smiley Sans 等）通过 `visonic-fonts/` 中的 CSS 从 CDN 加载，需联网才能生效；离线时会自动回退到系统字体，不影响使用。Streamer 系列与 Glass 系列不依赖任何字体包。

**Q：动画太多想关掉怎么办？**
开启系统"减少动态效果"（Windows：设置 → 辅助功能 → 视觉效果；macOS：系统设置 → 辅助功能 → 显示 → 减少动态效果），所有主题会自动关闭动画。

**Q：主题在亮色 / 暗色模式间如何切换？**
Egoism 系列每款主题自动跟随 Typora 的昼夜模式适配；Streamer、Glass 与 Master 系列通过不同的主题文件区分（如 `streamer-sakura`、`streamer-sunset`、`glass-glacier`、`master-kyoto`、`master-cobalt` 为浅色明亮调，其余为深色暗调）。

## 开发验证

运行 `bash -n install.sh` 和 `python3 -m unittest discover -s tests -v`。测试在临时目录验证安装、现有主题保留、默认桥接备份、Linux XDG 配置路径、残缺安装包中止、CSS 本地依赖完整性、命名规范与无障碍/打印契约。GitHub Actions 在 Linux 和 macOS 上执行这些检查；Typora 实际渲染及 Windows 交互安装仍需对应系统验收。

## 更新日志

查看 [CHANGELOG.md](CHANGELOG.md) 了解各版本变更。

## 许可

本项目基于 MIT 协议发布，可以自由使用、修改和分发。
