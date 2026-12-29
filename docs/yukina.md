# Yukina 主题

## 浅色与深色

在 [config/theme.tex](../config/theme.tex) 选择 `light` 或 `dark`。第一条配置适用于日常演示、讲者版和完整示例，讲义使用另一条浅色配置。定理盒、标题、列表和页脚会随主题配色变化。

```latex
\mode<beamer>{\usetheme[dark]{Yukina}}
\mode<handout>{\usetheme[light]{Yukina}}
```

模板采用 `ctexbeamer`，日常入口设置 16:9、10 pt。中文字体由 ctex 处理，主题使用 Beamer 的衬线字体方案，默认西文为 Latin Modern。

## 标题帧和页脚

默认在部分、节、小节的开头插入带编号的标题帧。这些过渡帧使用 `noframenumbering`。若不需要某级过渡帧，可在 `config/theme.tex` 的主题加载语句后加入对应的空钩子，例如 `\AtBeginSubsection{}`。其他两级对应 `\AtBeginPart{}` 和 `\AtBeginSection{}`。

标题页使用题名和作者、日期、单位的完整值。页脚使用作者、单位和日期的简写，居中显示并省略空项，右端独立显示当前帧号和总帧数。可以在元信息文件用 `\author[简称]{全名}` 等命令单独设置页脚文字。底部细线按当前帧号与总帧数的比例填充。模板默认隐藏章节导航与导航图标。需要重新配置时，在主题中分别调整 `\insertsectionnavigationhorizontal` 和 `navigation symbols` 模板。

## 主题文件

| 文件 | 职责 |
|---|---|
| [beamerthemeYukina.sty](../beamerthemeYukina.sty) | 处理 `light`、`dark` 选项，加载四个组件 |
| [beamercolorthemeYukina.sty](../beamercolorthemeYukina.sty) | 学术配色、深浅配色和 Beamer 颜色映射 |
| [beamerfontthemeYukina.sty](../beamerfontthemeYukina.sty) | 衬线设置及标题、页脚等字号 |
| [beamerinnerthemeYukina.sty](../beamerinnerthemeYukina.sty) | 标题页、目录条目、列表、图片标题和过渡帧 |
| [beamerouterthemeYukina.sty](../beamerouterthemeYukina.sty) | 帧标题、页脚和进度条 |

共享文档装配见 [deck.tex](../deck.tex)，数学环境和符号位于 `preamble/`。调整主题后，按[维护与验证](maintenance.md)检查输出。
