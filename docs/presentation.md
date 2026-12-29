# 编写数学课件

在 [config/metadata.tex](../config/metadata.tex) 填写题名、作者、单位和日期，从 [Content/index.tex](../Content/index.tex) 开始写正文。日常演示、讲义和讲者版共用这些文件。完整示例使用单独的[元信息](../config/demo-metadata.tex)和[正文](../Content/demo.tex)。

## 节与帧

简短演示可直接在 `Content/index.tex` 写节标题和帧。内容较多时，可参照[完整示例正文](../Content/demo.tex)按节、小节拆分，再通过目录里的 `index.tex` 汇总帧文件。

```latex
\part{第一部分}
\section{节}
\subsection{小节}
\begin{frame}{帧标题}
  \begin{itemize}
    \item 第一项
    \item<2-> 第二项分步出现
  \end{itemize}
\end{frame}
```

主题在 `\part`、`\section` 和 `\subsection` 开头自动插入标题帧。使用 `\part` 时，把目录帧放在相应的 `\part` 后面，让 `\tableofcontents` 列出当前部分的节。标题帧的调整方法见 [Yukina 主题](yukina.md#标题帧和页脚)。

普通帧的每个显示步骤要容纳在一页内。较长的证明建议按论证步骤拆成多帧，同时保留陈述的假设、结论和证明边界。并列公式可用 `align`、`align*` 或 `aligned` 对齐，有序条目用 `enumerate` 编号。如何安排演示和讲义中的分步内容，见[输出版本](outputs.md#控制逐步显示)。

## 定理与引用

编号类环境的两个参数依次为标题和标签。定理类共用按节重置的 `mathcount`，习题用自己的 `exercisecount`。标签按整份课件保持唯一，引用用 `\ref`。页脚帧号和定理编号各自计数。

```latex
\begin{theorem}{欧拉恒等式}{thm:euler}
  $e^{i\theta} = \cos\theta + i\sin\theta$
\end{theorem}
\begin{proof}
  由泰勒展开直接得到。
\end{proof}
```

| 用途 | 环境 |
|---|---|
| 定义、公理、假设 | `definition`、`axiom`、`hypothesis` |
| 定理和相关结果 | `theorem`、`lemma`、`proposition`、`corollary`、`metatheorem`、`criteria` |
| 例、注记、问题 | `example`、`remark`、`problem` |
| 习题、解答、答案 | `exercise`、`solution`、`answer` |
| 其他陈述 | `algorithm`、`convention`、`alarm`、`comment`、`recall`、`notation`、`sketch` |
| 证明、提示和代码 | `proof`（自动加 ∎）、`hint`（可选标题）、`code`（listings） |

把 Math-Note 的内容改写为幻灯片时，共享环境通常可保留基本写法。请检查数学宏、编号和引用方式，并让每个显示步骤符合帧高。课件使用 Beamer 颜色盒和 `\ref`，Math-Note 的跨页定理盒、定位引用等用法要按课件结构调整。

可从模板根目录编译 [examples/theorem.tex](../examples/theorem.tex)，查看定理框、证明与跨帧引用。编号及标签的实现见 [preamble/environments.tex](../preamble/environments.tex)。

## 数学符号、交换图与源码

[数学符号库](../preamble/macros.tex)提供 `\N \Z \Q \R \C`、`\Hom \End \Aut`、`\GL \SL \SO` 等命令。[quiver.sty](../quiver.sty)支持 quiver 导出的 `tikz-cd` 交换图。转写原图时请保留节点次序、箭头起讫、标签位置和箭头样式。普通插图可放进 `Figures/`。

对含原样字符、listings 或通常用 `&` 分列的 `tikzcd` 帧，按示例写 `[fragile]`。若看到 `Single ampersand used with wrong catcode`，先检查该选项。

```latex
\begin{frame}[fragile]{交换图}
  \[ \begin{tikzcd} A \arrow[r, "f"] & B \end{tikzcd} \]
\end{frame}
```

另见[交换图示例](../Content/02_Test_Section/01_Diagram/01_diagram.tex)和[代码示例](../Content/02_Test_Section/03_Code_Math/01_code.tex)。各示例帧可从 [demo.tex](../demo.tex) 一起查看。
