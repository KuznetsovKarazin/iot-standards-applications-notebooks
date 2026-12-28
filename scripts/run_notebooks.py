"""Execute the notebooks in clean kernels and compare their results with the book.

usage: python scripts/run_notebooks.py [chapter ...]      without arguments all 26 are run
Executed copies are written to results/; the notebooks themselves are not changed.
"""
import json
import re
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "notebooks"
RESULTS = ROOT / "results"


def run(path):
    """Return a short report, and True if the results agree with the reference."""
    start = time.perf_counter()
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=1800,
        kernel_name="python3",
        resources={"metadata": {"path": str(FOLDER)}},
    )
    try:
        client.execute()
    except CellExecutionError as error:
        return f"execution failed\n{error}", False
    finally:
        RESULTS.mkdir(exist_ok=True)
        nbformat.write(notebook, RESULTS / path.name)
    last = [cell for cell in notebook.cells if cell.cell_type == "code"][-1]
    text = "".join(out.get("text", "") for out in last.outputs)
    found = re.search(r"Outside documented variability: (\d+)", text)
    seconds = time.perf_counter() - start
    if not found:
        return f"no comparison found, {seconds:.0f} s", False
    summary = text.strip().splitlines()[0]
    if found[1] != "0":  # name the first fields, so that the reason can be found
        report = max(FOLDER.glob(f"work/{path.name[:4]}_*/runs/comparison.json"),
                     key=lambda file: file.stat().st_mtime)
        for row in json.loads(report.read_text(encoding="utf-8"))["differences"][:20]:
            print("   ", row["path"], row["reference"], "->", row["observed"])
    return f"{summary}, {seconds:.0f} s", found[1] == "0"


def main():
    chapters = {int(value) for value in sys.argv[1:]} or set(range(1, 27))
    found = [int(path.name[2:4]) for path in FOLDER.glob("ch*.ipynb")]
    wrong = sorted(number for number in chapters if found.count(number) != 1)
    if wrong:
        print("exactly one notebook is expected for each chapter; check:", wrong)
        return True
    failed = []
    for path in sorted(FOLDER.glob("ch*.ipynb")):
        number = int(path.name[2:4])
        if number not in chapters:
            continue
        report, passed = run(path)
        print(f"{path.name}: {report}", flush=True)
        if not passed:
            failed.append(number)
    print("failed chapters:", failed or "none")
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
