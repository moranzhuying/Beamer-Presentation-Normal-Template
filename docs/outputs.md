# 演示、讲义与讲者版

| 输出 | 编译入口 | 用途 |
|---|---|---|
| 演示 | [main.tex](../main.tex) | 保留逐步显示，隐藏备注 |
| 讲义 | [handout.tex](../handout.tex) | 默认浅色，合并各帧的显示步骤，隐藏备注 |
| 讲者版 | [presenter.tex](../presenter.tex) | 左侧显示幻灯片，右侧显示讲者备注 |
| 完整示例 | [demo.tex](../demo.tex) | 展示定理、交换图、图片、代码及分步公式 |

前三个入口读取同一套题名和正文。编译方法见 [README](../README.md#快速开始)。

## 控制逐步显示

一个 `frame` 可以生成多张 PDF 页。`\pause` 让后续内容分步出现。`\only<2->` 从第二步起插入其中的内容，`\uncover<1,3>` 保留空间并在第一步和第三步显示内容。讲义会合并显示步骤，若同一版面位置要依次替换公式，给各状态写出 `handout` 规则。

```latex
\begin{frame}{演示与讲义中的公式}
  \begin{overlayarea}{\linewidth}{2.3cm}
    \only<1|handout:0>{展开平方 \[(x+1)(x+1).\]}
    \only<2|handout:1>{合并同类项 \[x^2+2x+1.\]}
  \end{overlayarea}
  \note<2>{讲者提示：请听众说明中间项的系数从何而来。}
\end{frame}
```

这里的 `handout:0` 隐藏中间式，`handout:1` 在讲义中保留最终式。为不同步骤设定固定显示区域，可以减少公式切换时的版面移动。以上写法见[分步公式帧](../examples/overlay-frame.tex)，可在模板根目录编译 [examples/overlay.tex](../examples/overlay.tex) 单独查看演示过程。

## 使用讲者备注

在需要提示的帧里加入 `\note{...}`，或用 `\note<2>{...}` 将提示放在特定显示步骤。`presenter.tex` 用 `pgfpages` 生成右侧备注的双屏版。采用支持 Beamer 双屏布局的 PDF 阅读器，正式演示前确认投影只显示左半页。课后分发使用 `handout.pdf`，在线展示使用 `main.pdf`，讲者版留给讲者使用。

检查成品时，打开演示、讲义和讲者版各浏览一遍。注意需要排除的讲者备注、讲义中的叠印，以及每个显示步骤的面积。自动检查范围见[维护与验证](maintenance.md)。
