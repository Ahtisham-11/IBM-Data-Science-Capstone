"""Execute Python notebook cells in order when a socket-based kernel is unavailable.

This is a verification fallback, not a Jupyter UI or kernel test. It records that
limitation in notebook metadata and preserves genuine text, tables and figures.
Run from any directory: python audit/execute_notebook_cells.py notebooks/file.ipynb
"""
from __future__ import annotations

import ast
import base64
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import traceback

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat


def normalize(nb):
    nb.nbformat = 4
    nb.nbformat_minor = 5
    used = set()
    for i, cell in enumerate(nb.cells):
        candidate = cell.get("id") or hashlib.sha256(
            f"{i}:{cell.source}".encode()
        ).hexdigest()[:12]
        if candidate in used:
            candidate = f"{candidate[:50]}-{i}"
        cell.id = candidate
        used.add(candidate)
        if cell.cell_type != "code":
            cell.pop("outputs", None)
            cell.pop("execution_count", None)
        else:
            cell.outputs = []
            cell.execution_count = None
    return nb


def run(path):
    path = Path(path).resolve()
    nb = normalize(nbformat.read(path, as_version=4))
    nbformat.validate(nb)
    scope = {"__name__": "__main__", "__file__": str(path)}
    count = 0
    records = []
    previous_cwd = Path.cwd()
    os.chdir(path.parent)
    results = path.parent.parent / "results"
    results.mkdir(exist_ok=True)
    try:
        for index, cell in enumerate(nb.cells):
            if cell.cell_type != "code" or not cell.source.strip():
                continue
            count += 1
            cell.execution_count = count
            out, err = io.StringIO(), io.StringIO()
            figure_count = 0
            stdout_pos = 0

            def flush_stdout():
                nonlocal stdout_pos
                new = out.getvalue()[stdout_pos:]
                stdout_pos = out.tell()
                if new:
                    cell.outputs.append(nbformat.v4.new_output("stream", name="stdout", text=new))

            def show(*args, **kwargs):
                nonlocal figure_count
                flush_stdout()
                for number in plt.get_fignums():
                    fig = plt.figure(number)
                    buffer = io.BytesIO()
                    fig.savefig(buffer, format="png", dpi=140, bbox_inches="tight")
                    payload = buffer.getvalue()
                    name = f"{path.stem}_cell{index}_{figure_count}.png"
                    (results / name).write_bytes(payload)
                    cell.outputs.append(nbformat.v4.new_output(
                        "display_data", data={"image/png": base64.b64encode(payload).decode()}, metadata={}
                    ))
                    figure_count += 1
                plt.close("all")

            plt.show = show
            try:
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    tree = ast.parse(cell.source)
                    if tree.body and isinstance(tree.body[-1], ast.Expr):
                        last = tree.body.pop()
                        exec(compile(tree, str(path), "exec"), scope)
                        value = eval(compile(ast.Expression(last.value), str(path), "eval"), scope)
                    else:
                        exec(compile(tree, str(path), "exec"), scope)
                        value = None
                    flush_stdout()
                    if value is not None:
                        data = {"text/plain": repr(value)}
                        if callable(getattr(value, "_repr_html_", None)):
                            html = value._repr_html_()
                            if html:
                                data["text/html"] = html
                        cell.outputs.append(nbformat.v4.new_output(
                            "execute_result", execution_count=count, data=data, metadata={}
                        ))
                    if plt.get_fignums():
                        show()
                if err.getvalue():
                    cell.outputs.append(nbformat.v4.new_output("stream", name="stderr", text=err.getvalue()))
                records.append({"cell": index, "execution_count": count, "status": "passed"})
            except Exception as exc:
                flush_stdout()
                cell.outputs.append(nbformat.v4.new_output(
                    "error", ename=type(exc).__name__, evalue=str(exc), traceback=traceback.format_exc().splitlines()
                ))
                records.append({"cell": index, "execution_count": count, "status": "failed", "error": str(exc)})
                raise
            finally:
                nb.metadata["audit_execution"] = {
                    "method": "Sequential Python AST execution with captured stdout, stderr, expressions and matplotlib figures",
                    "limitation": "Jupyter kernel/UI execution was blocked by the environment's socket restrictions; not a Jupyter Run All test.",
                    "python": sys.version.split()[0],
                    "cells": records,
                }
                nbformat.validate(nb)
                nbformat.write(nb, path)
    finally:
        os.chdir(previous_cwd)
    print(json.dumps({"notebook": path.name, "executed_code_cells": count, "status": "passed"}))


if __name__ == "__main__":
    for filename in sys.argv[1:]:
        run(filename)
