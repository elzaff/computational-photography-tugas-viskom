"""Menjalankan seluruh notebook dan mereproduksi semua tabel serta figure dari data/raw/.

    python run_all.py

Semua kode ada di notebook. File ini hanya memicu eksekusinya, setara dengan "Run All".
"""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "5054241020_ImageInpainting.ipynb"

notebook = nbformat.read(NOTEBOOK, as_version=4)
client = NotebookClient(notebook, timeout=None, kernel_name="python3",
                        resources={"metadata": {"path": str(ROOT)}})
try:
    client.execute()
finally:
    nbformat.write(notebook, NOTEBOOK)  # output tetap tersimpan walaupun ada cell yang gagal
print("Selesai. Output ada di results/ dan di dalam notebook.")
