#!/usr/bin/env python3
"""Build the December 12 research notes with Pandoc, XeLaTeX and Latin Modern."""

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
HEADER = r"""
\usepackage{fancyhdr}
\definecolor{ink}{HTML}{20465C}
\definecolor{link}{HTML}{006080}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\sffamily\color{ink}Connes--KK\quad /\quad Research note NUMBER}
\fancyhead[R]{\small\sffamily\color{ink}12 December 2026}
\fancyfoot[L]{\footnotesize\sffamily\color{ink}GPT-6.3 Astra}
\fancyfoot[R]{\small\sffamily\color{ink}\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\renewcommand{\arraystretch}{1.15}
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000
\AtBeginDocument{\hypersetup{colorlinks,urlcolor=link,linkcolor=link,
  pdftitle={TITLE},pdfauthor={GPT-6.3 Astra},pdfsubject={Connes--KK research note NUMBER}}}
"""


def web_links(node):
    """Preserve same-document labels and resolve paths relative to results/issues."""
    if isinstance(node, dict):
        if node.get("t") == "Link":
            target = node["c"][-1]
            if not target[0].startswith("#"):
                target[0] = urljoin(WEB, target[0])
        for item in node.values():
            web_links(item)
    elif isinstance(node, list):
        for item in node:
            web_links(item)


def build(number):
    source = ISSUES / f"{number}.md"
    # The running head already carries the date on each page.
    body = source.read_text().replace("\n\n**12 December 2026.** ", "\n\n", 1)
    title = body.splitlines()[0].removeprefix("# ")
    doc = json.loads(subprocess.check_output(
        ["pandoc", "-f", "markdown+tex_math_dollars", "-t", "json"], input=body, text=True))
    web_links(doc)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        header = work / "header.tex"
        header.write_text(HEADER.replace("NUMBER", number).replace("TITLE", title))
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
                env=dict(os.environ, SOURCE_DATE_EPOCH="1797033600", TZ="UTC"))
            if run.returncode:
                raise RuntimeError(f"{source.name}\n{run.stdout[-1800:]}")
        log = (work / "note.log").read_text()
        errors = re.findall(r"^.*(?:Overfull|Missing character|undefined references).*$", log, re.M)
        if errors:
            raise RuntimeError(source.name + "\n" + "\n".join(errors))
        target = source.with_suffix(".pdf")
        shutil.copyfile(work / "note.pdf", target)
        print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", help="Issue numbers (default 32 to 35)")
    for number in parser.parse_args().numbers or ["32", "33", "34", "35"]:
        if number not in {"32", "33", "34", "35"}:
            parser.error("Choose issue numbers from 32 to 35")
        build(number)
