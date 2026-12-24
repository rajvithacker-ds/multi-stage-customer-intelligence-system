"""Rebuild app.zip, the bundle index.html loads in the browser.

Run from the project root after changing the app: python build_app_zip.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FOLDERS = ["streamlit_app", "src", "models", "Dataset"]

with zipfile.ZipFile(ROOT / "app.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for folder in FOLDERS:
        for f in sorted((ROOT / folder).rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f.relative_to(ROOT).as_posix())
