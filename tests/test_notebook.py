"""Execute the new notebook on fictional input without saving outputs."""
from pathlib import Path
import pandas as pd
import nbformat
from nbclient import NotebookClient
from src.analytics import YEARS, UNIT

ROOT = Path(__file__).resolve().parents[1]

def test_notebook_executes(tmp_path, monkeypatch):
    rows = []
    for i, (code, region) in enumerate([("AAA", "Fictional North"), ("BBB", "Fictional North"), ("CCC", "Fictional South")]):
        row = {"Country Name": code, "country_code": code, "Region": region, "Indicator Name": UNIT}
        row.update({str(y): float(i + 1) + (y - 1990) / 10 for y in YEARS})
        rows.append(row)
    rows[0]["1990"] = None
    path = tmp_path / "fictional.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    monkeypatch.setenv("CARBON_ATLAS_CSV", str(path))
    nb = nbformat.read(ROOT / "notebooks/carbon_atlas_local_analysis.ipynb", as_version=4)
    nbformat.validate(nb)
    assert all(not cell.outputs for cell in nb.cells if cell.cell_type == "code")
    executed = NotebookClient(nb, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}).execute()
    assert all(not any(output.output_type == "error" for output in cell.outputs)
               for cell in executed.cells if cell.cell_type == "code")
