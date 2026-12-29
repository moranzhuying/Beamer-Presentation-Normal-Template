# Beamer-Presentation-Normal

面向数学讲座与课程演示的 `ctexbeamer` 模板。Yukina 主题提供深浅配色、数学陈述环境与帧号进度条，同一份课件可生成演示、讲义和讲者版。

## 快速开始

| 用途 | 编辑位置 | 编译入口 |
|---|---|---|
| 日常演示 | [Content/index.tex](Content/index.tex) | [main.tex](main.tex) |
| 学生讲义 | 共用演示正文 | [handout.tex](handout.tex) |
| 讲者版 | 在正文帧中加入 `\note{...}` | [presenter.tex](presenter.tex) |
| 完整示例 | [Content/demo.tex](Content/demo.tex) | [demo.tex](demo.tex) |
| 标题、作者、单位与日期 | [config/metadata.tex](config/metadata.tex) | 对应日常入口 |
| 主题深浅 | [config/theme.tex](config/theme.tex) | 对应入口，讲义默认浅色 |

先建立输出目录。下例使用工作区相对路径，独立工程改为自己的构建目录；从模板根目录运行 XeLaTeX 两次：

```powershell
xelatex -interaction=nonstopmode "-output-directory=../../../tmp/build/beamer-main" main.tex
```

编译其他版本时替换表中的入口，并为每个版本使用独立输出目录。讲义与备注的检查方式见[演示、讲义与讲者版](docs/outputs.md)。

## 模板特点

- 默认使用 16:9 中文幻灯片版式；可按部分、节、小节组织内容，也可直接写普通帧。
- 数学环境包含定义、定理、证明、例与习题；提供数学符号库和 quiver 交换图支持。
- Yukina 提供深浅配色；页脚显示作者、单位、日期、帧号与进度条，空元信息字段自动省略。
- 演示保留逐步显示；默认浅色的讲义按步骤规则合并内容；讲者版并排输出幻灯片与讲者备注。

## 文件与示例

| 位置 | 职责 |
|---|---|
| `Content/`、`Figures/` | 帧正文与图片 |
| `config/` | 元信息、演示示例元信息与主题选择 |
| [deck.tex](deck.tex) | 各入口共享的导言与正文装配 |
| `preamble/` | 数学环境、引用、布局与符号 |
| `beamerthemeYukina.sty` 及四个组件 | 主题入口、配色、字体、内部主题与外部主题 |
| `examples/` | [分步公式示例](examples/overlay.tex)与[定理与引用示例](examples/theorem.tex)，各自从模板根目录编译 |
| `tests/` | XeLaTeX 编译与 PDF 验证 |

## 指南

- [编写数学课件](docs/presentation.md)：节与帧、定理、引用、交换图与代码。
- [演示、讲义与讲者版](docs/outputs.md)：逐步显示的输出规则与双屏备注。
- [Yukina 主题](docs/yukina.md)：深浅模式、标题帧、页脚与主题组件。
- [课件模板的维护与验证](docs/maintenance.md)：回归测试、主题识别与编辑器补全。

## 边界

模板使用 XeLaTeX、ctex 与 Beamer。改写 Math-Note 书稿时按帧高、逐步显示、数学宏与引用方式调整内容；两套模板各自维护样式组件。

## 更新日志

见 [CHANGELOG.md](CHANGELOG.md)。
