# 课件模板的维护与验证

## 编译回归

从模板根目录运行以下命令。探针需要 XeLaTeX 以及可导入 `pymupdf` 的 Python 环境，使用 `--engine` 可以指定 XeLaTeX 的可执行文件路径，使用 `--output-root` 可以指定输出父目录。

```powershell
python -X utf8 -B tests/compile_probe.py
```

[编译探针](../tests/compile_probe.py)每次建立独立目录，默认在工作区的 `tmp/build/` 内。它对日常入口、两个独立示例和各模式下的完整演示各编译两遍，保存 PDF、编译日志和两遍终端输出。检查覆盖第二遍的编译错误、版面溢出、缺字、未解析引用与重复标签。PDF 侧检查演示中的分步公式、讲义中的最终式、备注的可见范围、双屏尺寸、主题深浅和内部引用链接。

需要与主题拆分前的版面比较时，可给探针加 `--baseline "旧版主题路径"`，指向拆分前的完整 `beamerthemeYukina.sty`。脚本用当前示例分别编译两套主题，并逐页比较深浅演示、讲义和讲者版的尺寸与画面。

若探针报失败，先在它打印的路径中找到对应目标，再检查 `pass-1.txt`、`pass-2.txt` 或 `deck.log`。课件自身的内容和备注也应在实际准备使用的阅读器中核对。

## 在 TeXStudio 中识别 Yukina

若 XeLaTeX 可以正常编译，「Beamer 主题 Yukina 没找到」可能来自编辑器的静态检查。实际编译失败时，先确认工作目录是模板根目录，并核对 [Yukina 的五个主题文件](yukina.md#主题文件)是否齐全。

若编辑器需要从用户 TeX 树找主题，可将五个 `.sty` 一起放入用户 TeX 树的 `tex/latex/beamer/themes/yukina/`，再重启 TeXStudio。已有用户级安装时，将五个文件一起更新到原安装目录。仓库根目录编译时优先加载项目中的主题。

## 刷新环境补全

从模板根目录运行下列命令会从 `preamble/environments.tex` 重新生成 [项目补全文件](../cwl/yukina-beamer.cwl)，同时写入用户级 TeXStudio 补全目录。可把自定义输出路径作为脚本的第一个参数，以更换用户级输出位置。

```powershell
python -X utf8 update_cwl.py
```

重启 TeXStudio 后可在补全选项中勾选 `yukina-beamer.cwl`。脚本实现见 [update_cwl.py](../update_cwl.py)。
