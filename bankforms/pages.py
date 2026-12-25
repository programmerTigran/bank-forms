import shutil, subprocess
from . import core

def folder():
    return core.STORE.parent / "originals"

def find(stem):
    return next((p for p in folder().glob("*") if p.stem == stem), None)

def keep(stem, ext, data):
    folder().mkdir(parents=True, exist_ok=True)
    if find(stem):
        find(stem).unlink()
    (folder() / (stem + ext.lower())).write_bytes(data)

def names():
    return sorted(p.stem for p in folder().glob("*"))

def to_pdf(stem):
    source, out = find(stem), core.STORE.parent / "pages"
    pdf = out / (stem + ".pdf")
    if pdf.exists() and pdf.stat().st_mtime >= source.stat().st_mtime:
        return pdf
    office = shutil.which("soffice")
    if not office:
        raise RuntimeError("sudo apt install libreoffice-writer")
    out.mkdir(parents=True, exist_ok=True)
    extra = ["--infilter=Text (encoded):UTF8"] if source.suffix == ".txt" else []
    subprocess.run([office, "--headless", *extra, "--convert-to", "pdf", "--outdir", str(out), str(source)],
                   check=True, capture_output=True, timeout=180)
    return pdf
