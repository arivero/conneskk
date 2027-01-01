#!/usr/bin/env python3
"""Build selected research notes with Pandoc, XeLaTeX and Latin Modern."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urljoin

ISSUES = Path(__file__).resolve().parents[1] / "results" / "issues"
WEB = "https://github.com/arivero/conneskk/blob/master/results/issues/"
DECEMBER = ("32", "33", "34", "35")
EDITIONS = {
    **{n: ("12 December 2026", "GPT-6.3 Astra", "1797033600") for n in DECEMBER},
    "44": ("1 January 2027", "OpenAI Codex", "1798761600"),
    "118": ("1 January 2027", "Claude Opus 5.6 and OpenAI Codex", "1798761600"),
}
HEADER = r"""
\usepackage{fancyhdr}
\providecommand{\lt}{<}
\providecommand{\gt}{>}
\definecolor{ink}{HTML}{20465C}
\definecolor{link}{HTML}{006080}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\sffamily\color{ink}Connes--KK\quad /\quad Research note NUMBER}
\fancyhead[R]{\small\sffamily\color{ink}DATE}
\fancyfoot[L]{\footnotesize\sffamily\color{ink}AUTHOR}
\fancyfoot[R]{\small\sffamily\color{ink}\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\arraystretch}{1.15}
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000
\AtBeginDocument{\hypersetup{colorlinks,urlcolor=link,linkcolor=link,
  pdftitle={TITLE},pdfauthor={AUTHOR},pdfsubject={Connes--KK research note NUMBER}}}
"""


def web_links(node, base):
    """Preserve same-document labels and resolve paths beside the source."""
    if isinstance(node, dict):
        if node.get("t") == "Link":
            target = node["c"][-1]
            if not target[0].startswith("#"):
                target[0] = urljoin(base, target[0])
        for item in node.values():
            web_links(item, base)
    elif isinstance(node, list):
        for item in node:
            web_links(item, base)


def build(number):
    date, author, epoch = EDITIONS[number]
    source = ISSUES / f"{number}.md"
    target, base = source.with_suffix(".pdf"), WEB
    if number == "118":
        source = ISSUES.parent / "118_third_lepton_moment.md"
        target = ISSUES.parents[1] / "docs" / "lepton_current_moments.pdf"
        base = urljoin(WEB, "../")
    # The running head already carries the date on each page.
    body = source.read_text().replace(f"\n\n**{date}.** ", "\n\n", 1)
    title = body.splitlines()[0].removeprefix("# ")
    doc = json.loads(subprocess.check_output(
        ["pandoc", "-f", "markdown+tex_math_dollars", "-t", "json"], input=body, text=True))
    web_links(doc, base)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        header = work / "header.tex"
        header.write_text(HEADER.replace("NUMBER", number).replace("DATE", date)
                          .replace("AUTHOR", author).replace("TITLE", title))
        subprocess.run(
            ["pandoc", "-f", "json", "-s", "-t", "latex", "-H", header,
             "-V", "colorlinks=true", "-V", "papersize=a4",
             "-V", "geometry=margin=22mm,headheight=14pt,headsep=6mm",
             "-o", "note.tex"], cwd=work, input=json.dumps(doc), text=True, check=True)
        for _ in range(2):
            run = subprocess.run(
                ["xelatex", "-no-shell-escape", "-interaction=nonstopmode",
                 "-halt-on-error", "note.tex"], cwd=work, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, text=True,
                env=dict(os.environ, SOURCE_DATE_EPOCH=epoch, TZ="UTC"))
            if run.returncode:
                raise RuntimeError(f"{source.name}\n{run.stdout[-1800:]}")
        log = (work / "note.log").read_text()
        errors = re.findall(r"^.*(?:Overfull|Missing character|undefined references).*$", log, re.M)
        if errors:
            raise RuntimeError(source.name + "\n" + "\n".join(errors))
        shutil.copyfile(work / "note.pdf", target)
        print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", help="Note numbers (default 32 to 35)")
    for number in parser.parse_args().numbers or DECEMBER:
        if number not in EDITIONS:
            parser.error("Choose a note from " + ", ".join(EDITIONS))
        build(number)
