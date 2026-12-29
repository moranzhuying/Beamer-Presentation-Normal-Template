"""Compile Yukina entry points in both
themes and inspect the results.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = next(
    (parent for parent in ROOT.parents if (parent / "Learning/LaTeXTemplate").is_dir()),
    ROOT,
)
DEFAULT_ENGINE = shutil.which("xelatex") or r"C:\texlive\2025\bin\windows\xelatex.exe"
DIAGNOSTICS = re.compile(
    r"^!|^Overfull \\[hv]box|Missing character:|There were undefined |multiply[- ]defined",
    re.IGNORECASE | re.MULTILINE,
)
DEMO_CONTENT = (
    r"\def\YukinaMetadata{./config/demo-metadata}\def\YukinaContent{./Content/demo}"
)


def compile_deck(engine, work, source, target, entry):
    output = work / target
    output.mkdir()
    command = [
        engine,
        "-no-shell-escape",
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-jobname=deck",
        f"-output-directory={output}",
        entry,
    ]
    for number in (1, 2):
        transcript = output / f"pass-{number}.txt"
        with transcript.open("w", encoding="utf-8", newline="") as console:
            process = subprocess.run(
                command, cwd=source, stdout=console, stderr=subprocess.STDOUT
            )
        if process.returncode:
            raise RuntimeError(f"{target} 第 {number} 遍失败，见 {transcript}")
    log = output / "deck.log"
    if DIAGNOSTICS.search(log.read_text(encoding="utf-8", errors="replace")):
        raise RuntimeError(f"{target} 第二遍日志检查失败，见 {log}")
    pdf = output / "deck.pdf"
    with pymupdf.open(pdf) as doc:
        if len(doc) == 0:
            raise RuntimeError(f"{target} 的 PDF 无页面")
        print(f"{target} {len(doc)} 页", flush=True)
    return pdf


def compact_text(page):
    return "".join(page.get_text().split())


def verify_modes(pdfs):
    with ExitStack() as stack:

        def open_deck(key):
            return stack.enter_context(pymupdf.open(pdfs[key]))

        public = open_deck("demo-light")
        dark = open_deck("demo-dark")
        handout = open_deck("demo-handout")
        presenter = open_deck("demo-presenter")
        for doc in (public, dark, handout):
            for page in doc:
                if "讲者提示" in compact_text(page):
                    raise RuntimeError("讲者备注出现在公开 PDF")
        if "展开平方" not in compact_text(
            public[-2]
        ) or "合并同类项" not in compact_text(public[-1]):
            raise RuntimeError("演示未分别显示两步公式")
        final_handout = compact_text(handout[-1])
        if (
            "展开平方" in final_handout
            or final_handout.count("合并同类项") != 1
            or len(handout) >= len(public)
        ):
            raise RuntimeError("讲义未将示例合并为单页最终式")
        if (
            "讲者提示" not in compact_text(presenter[-1])
            or presenter[-1].rect.width < 1.95 * public[-1].rect.width
        ):
            raise RuntimeError("讲者版缺少备注或双屏版面")
        for doc, expected_dark in ((public, False), (dark, True), (handout, False)):
            rgb = doc[0].get_pixmap().pixel(1, 1)
            if (max(rgb) < 80) != expected_dark:
                raise RuntimeError("主题深浅与输出模式不一致")
        theorem = open_deck("example-theorem")
        target = theorem.resolve_names().get("thm:arithmetic-sum")
        if target is None or not any(
            link.get("page") == target["page"]
            and (
                link["kind"] == pymupdf.LINK_GOTO
                or link.get("nameddest") == "thm:arithmetic-sum"
            )
            for link in theorem[-1].get_links()
        ):
            raise RuntimeError("定理示例的内部引用未链接")


def compare_pdfs(current, baseline):
    with pymupdf.open(current) as new_doc, pymupdf.open(baseline) as old_doc:
        if len(new_doc) != len(old_doc):
            raise RuntimeError(f"页数与拆分前不一致：{current}")
        for number, (new_page, old_page) in enumerate(zip(new_doc, old_doc), 1):
            if (
                new_page.rect != old_page.rect
                or new_page.get_pixmap().samples != old_page.get_pixmap().samples
            ):
                raise RuntimeError(f"第 {number} 页与拆分前画面不同：{current}")


def copy_sources(work, name, *, dark=False, baseline=None):
    source = work / name
    ignore_builds = shutil.ignore_patterns(".git", "tmp", "__pycache__")

    def exclude_run(directory, names):
        ignored = set(ignore_builds(directory, names))
        if Path(directory).resolve() == work.parent:
            ignored.add(work.name)
        return ignored

    shutil.copytree(ROOT, source, ignore=exclude_run)
    if baseline is not None:
        shutil.copyfile(baseline, source / "beamerthemeYukina.sty")
    if dark:
        theme = source / "config/theme.tex"
        old = theme.read_text(encoding="utf-8")
        new = old.replace(
            r"\mode<beamer>{\usetheme[light]", r"\mode<beamer>{\usetheme[dark]"
        )
        if old == new:
            raise RuntimeError("未找到默认的浅色演示选项")
        theme.write_text(new, encoding="utf-8", newline="")
    return source


def demo_targets(light, dark):
    return {
        "demo-light": (light, "demo.tex"),
        "demo-dark": (dark, "demo.tex"),
        "demo-handout": (dark, DEMO_CONTENT + r"\input{handout.tex}"),
        "demo-presenter": (dark, DEMO_CONTENT + r"\input{presenter.tex}"),
    }


def compile_targets(engine, work, targets):
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {
            key: pool.submit(compile_deck, engine, work, source, key, entry)
            for key, (source, entry) in targets.items()
        }
        return {key: job.result() for key, job in jobs.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default=DEFAULT_ENGINE)
    parser.add_argument("--output-root", type=Path, default=WORKSPACE / "tmp/build")
    parser.add_argument(
        "--baseline", type=Path, help="拆分前的完整 beamerthemeYukina.sty"
    )
    args = parser.parse_args()
    if args.baseline is not None and not args.baseline.is_file():
        parser.error(f"基准文件不存在：{args.baseline}")
    args.output_root.mkdir(parents=True, exist_ok=True)
    work = Path(
        tempfile.mkdtemp(prefix="beamer-yukina-", dir=args.output_root.resolve())
    )
    print(f"验证目录: {work}", flush=True)
    dark = copy_sources(work, "source-dark", dark=True)
    targets = demo_targets(ROOT, dark)
    targets.update(
        {
            "starter": (ROOT, "main.tex"),
            "handout": (ROOT, "handout.tex"),
            "presenter": (ROOT, "presenter.tex"),
            "example-overlay": (ROOT, "examples/overlay.tex"),
            "example-theorem": (ROOT, "examples/theorem.tex"),
        }
    )
    current = compile_targets(args.engine, work, targets)
    verify_modes(current)
    if args.baseline is not None:
        baseline_light = copy_sources(work, "baseline-light", baseline=args.baseline)
        baseline_dark = copy_sources(
            work, "baseline-dark", baseline=args.baseline, dark=True
        )
        baseline = demo_targets(baseline_light, baseline_dark)
        old = compile_targets(
            args.engine, work, {f"baseline-{k}": value for k, value in baseline.items()}
        )
        for key in baseline:
            compare_pdfs(current[key], old[f"baseline-{key}"])
        print("深浅演示、讲义和讲者版逐页渲染与拆分前一致。")
    print("全部入口与输出模式验证通过。")


if __name__ == "__main__":
    main()
