"""Package the two finished editions or check the distributed files offline.

Default verification uses Python 3.10+ only. --build also needs SymPy, Poppler
pdfinfo and both original PDFs. It never adds those input PDFs to the archive.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "provenance/manifest.json"
CHECKS = "provenance/checks.txt"
ARCHIVE = ROOT / "output/twisted-universe.zip"
EDITIONS = {"technical": 41, "guide": 21}
ART = ("clocks", "doubling", "modes", "bounce", "signs", "turn")
SOURCES = {
    "P2": ("create a new spacetime*.pdf", 77,
           "80a968830552c9eec8be237be1ee1c6d05b98e0d141339b6927ff72b2946b6cf"),
    "P3": ("Gmail - gng.pdf", 48,
           "33916a6850dd8a027905084fbb8906244a22c34a94640460a85a5b386ca2aee9"),
}
PAYLOAD = sorted([
    "README.md", "LICENSE", "PROVENANCE.md", CHECKS,
    "tools/check_model.py", "tools/edition.py", "tools/release.py",
    *(f"docs/{name}.{ext}" for name in EDITIONS for ext in ("md", "tex", "pdf")),
    *(f"output/pdf/{name}.pdf" for name in EDITIONS),
    *(f"docs/figures/{name}.png" for name in ART),
    *(f"tools/{name}.{ext}" for name in ART for ext in ("tikz", "pdf")),
])


# Normalize Windows line endings before comparing source files. Never normalize binary figures or books.
def canonical(name):
    data = (ROOT / name).read_bytes()
    return data if name.endswith((".pdf", ".png")) else data.replace(b"\r\n", b"\n")


def fingerprint(data):
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


# Keep the original source PDFs out of the distribution. A rebuild first checks their identity and page count.
def inputs(required=False):
    for tag, (pattern, pages, digest) in SOURCES.items():
        paths = list(ROOT.glob(pattern))
        if not paths and not required:
            print(f"{tag} absent. Skipped optional input check.")
            continue
        require(len(paths) == 1, f"Expected one original for {tag}.")
        data = paths[0].read_bytes()
        require(fingerprint(data)["sha256"] == digest, f"{tag} digest mismatch.")
        if required:
            check_pages(data, pages)
        print(f"{tag} matches the archived source.")


def check_pages(data, pages):
    info = subprocess.check_output(["pdfinfo", "-"], input=data)
    match = re.search(rb"^Pages:\s+(\d+)", info, re.M)
    require(match and int(match[1]) == pages, f"Expected {pages} pages.")


# Check both the inventory and the bytes so a stale archive cannot pass on names alone.
def verify():
    record = json.loads(canonical(MANIFEST))
    require(sorted(record["files"]) == PAYLOAD, "Unexpected manifest inventory.")
    for path in PAYLOAD:
        require(fingerprint(canonical(path)) == record["files"][path], f"Mismatch in {path}.")
    print(f"Verified {len(PAYLOAD)} files against {MANIFEST}.")
    if ARCHIVE.exists():
        with ZipFile(ARCHIVE) as z:
            require(sorted(z.namelist()) == sorted(PAYLOAD+[MANIFEST]), "ZIP inventory mismatch.")
            for path in PAYLOAD+[MANIFEST]:
                require(z.read(path) == canonical(path), f"ZIP mismatch in {path}.")
        print("ZIP entries agree with the workspace.")


# Every citation key in a manuscript must have a definition and a matching destination in the PDF.
def check_links():
    all_refs = {}
    for name, pages in EDITIONS.items():
        md = canonical(f"docs/{name}.md").decode("utf-8")
        refs = dict(re.findall(r"^\[([A-Z]\d+)\]: (https://\S+)$", md, re.M))
        cited = set(re.findall(r"\[([A-Z]\d+)\](?!:)", md))
        require(set(refs) == cited, f"Check citations in {name}.")
        for key, url in refs.items():
            require(all_refs.setdefault(key, url) == url, f"Differing URLs for {key}.")
        pdf = canonical(f"output/pdf/{name}.pdf")
        require(canonical(f"docs/{name}.pdf") == pdf, f"PDF copies differ for {name}.")
        check_pages(pdf, pages)
        urls = subprocess.check_output(["pdfinfo", "-url", "-"], input=pdf).decode("utf-8")
        actual = set(re.findall(r"https?://\S+", urls))
        require(actual == set(refs.values()), f"PDF links differ in {name}: {actual ^ set(refs.values())}")
        print(f"{name} has {pages} pages and {len(actual)} distinct PDF targets matching Markdown.")
    return dict(sorted(all_refs.items()))


# Recompute the mathematical checks before refreshing the manifest and deterministic ZIP.
def build():
    subprocess.run([sys.executable, "tools/edition.py", "--check"], cwd=ROOT, check=True)
    refs = check_links()
    checks = subprocess.check_output([sys.executable, "tools/check_model.py"], cwd=ROOT)
    (ROOT / "provenance").mkdir(exist_ok=True)
    (ROOT / CHECKS).write_bytes(checks.replace(b"\r\n", b"\n"))
    files = {path: fingerprint(canonical(path)) for path in PAYLOAD}
    record = {
        "edition": "2026-12-31.2", "pages": EDITIONS, "citations": refs,
        "input_sha256": {tag: spec[2] for tag, spec in SOURCES.items()},
        "normalization": "PDF and PNG as stored. Text uses LF after replacing CRLF.",
        "files": files,
    }
    (ROOT / MANIFEST).write_bytes((json.dumps(record, indent=2)+"\n").encode("utf-8"))
    with ZipFile(ARCHIVE, "w") as z:
        for path in PAYLOAD+[MANIFEST]:
            info = ZipInfo(path, (2026, 12, 31, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, canonical(path), compress_type=ZIP_DEFLATED, compresslevel=9)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Refresh checks, manifest and ZIP.")
    args = parser.parse_args()
    inputs(args.build)
    if args.build:
        build()
    verify()
