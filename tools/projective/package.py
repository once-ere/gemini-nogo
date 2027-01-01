"""Assemble or verify the projective-space distribution and its reproducibility record."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from run import TASKS, ROOT

DOC=ROOT/"docs/echo"
MANIFEST=DOC/"manifest.json"
ZIP=ROOT/"output/projective-echo.zip"
PAGES={"echo-guide":10,"echo-technical":15}
FIGURES=("history","echo","identification","levels","transfer","corners")
LANGUAGES=("python","c","rust","wolfram","maple","matlab")


# List the release inputs explicitly. Keep generated compiler files and local application state out of the archive.
def paths():
    items=["LICENSE","tools/edition.py","tools/compare.py","examples/README.md","examples/comparison.txt",
           "examples/.gitattributes","docs/echo/PROVENANCE.md"]
    items.extend("tools/projective/"+x for x in (
        "check.py","run.py","package.py","publish.py","build-c.sh","requirements.txt",".gitattributes"))
    for book in PAGES:
        items.extend([f"docs/echo/{book}.md",f"docs/echo/{book}.tex",f"output/pdf/{book}.pdf"])
    for fig in FIGURES:
        items.append(f"docs/echo/figures/{fig}.png")
    for task,program in TASKS.items():
        folder=f"examples/{task}/"
        items.extend(folder+x for x in ("README.md","instructions.md","instructions.pdf","figures/draw.tex",
            f"figures/{'levels' if program=='spectrum' else program}.tikz",
            "code/python/main.py","code/python/plot.py","code/c/main.c","code/c/CMakeLists.txt",
            "code/rust/src/main.rs","code/rust/Cargo.toml","code/rust/Cargo.lock",
            "code/wolfram/main.wls","code/maple/main.mpl",f"code/matlab/echo_{program}.m"))
        # Bundle both reading formats beside each language, including in a standalone ZIP.
        items.extend(folder+f"code/{lang}/instructions.{ext}" for lang in LANGUAGES for ext in ("md","pdf"))
        items.extend(folder+f"results/{lang}.csv" for lang in LANGUAGES)
        if program=="echo":
            items.append(folder+"figures/identification.tikz")
    # Include a readable PDF next to every TeX source in the download.
    items += [Path(name).with_suffix(".pdf").as_posix() for name in items if name.endswith((".tex", ".tikz"))]
    return sorted(items)


# Normalize text for Windows and Linux checkouts. Preserve PDF and image bytes exactly.
def data(name):
    value=(ROOT/name).read_bytes()
    if name.endswith((".png",".pdf")):
        return value
    return value.replace(b"\r\n",b"\n")


def require(test,msg):
    if not test:
        raise SystemExit(msg)


# Recompute the numerical checks and manuscript sources before checking PDF metadata and links.
def validate():
    for script in (["check.py"],["publish.py","--check"]):
        subprocess.run([sys.executable,ROOT/"tools/projective"/script[0],*script[1:]],check=True)
    urls={}
    for name,number in PAGES.items():
        pdf=ROOT/"output/pdf"/(name+".pdf")
        require((DOC/pdf.name).read_bytes()==pdf.read_bytes(), name+" PDF copies differ")
        meta=subprocess.check_output(["pdfinfo",pdf]).decode("utf8","replace")
        require(int(re.search(r"^Pages:\s+(\d+)",meta,re.M)[1])==number, name+" page count")
        md=(DOC/(name+".md")).read_text(encoding="utf8")
        refs=dict(re.findall(r"^\[([A-Z]\d+)\]: (\S+)$",md,re.M))
        require(set(refs)==set(re.findall(r"\[([A-Z]\d+)\](?!:)",md)), name+" reference keys")
        for k,v in refs.items():
            require(urls.setdefault(k,v)==v,"Conflicting reference "+k)
        pdf_urls=subprocess.check_output(["pdfinfo","-url",pdf]).decode("utf8")
        require(set(re.findall(r"https?://\S+",pdf_urls))==set(refs.values()),name+" link targets")
        print(name,number,"pages and",len(refs),"link targets verified")
    names=paths()+["docs/echo/manifest.json"]
    for path in names:
        if not path.endswith(".md"):
            continue
        for link in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)",data(path).decode("utf8")):
            if link.startswith(("http://","https://","#")):
                continue
            target=((ROOT/path).parent/link.split("#")[0]).resolve().relative_to(ROOT).as_posix()
            require(target in names or any(s.startswith(target+"/") for s in names),path+" invalid link "+link)
    return urls


# Hash the payload only. The manifest cannot contain its own hash.
def record(urls):
    entries={}
    for name in paths():
        payload=data(name)
        entries[name]={"bytes":len(payload),"sha256":sha256(payload).hexdigest()}
    return {"pages":PAGES,"citations":dict(sorted(urls.items())),
            "text":"CRLF normalized to LF. PDFs and PNGs use exact file bytes.","files":entries}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify",action="store_true",help="Check the supplied manifest without replacing anything.")
    args=parser.parse_args()
    result=record(validate())
    names=paths()+["docs/echo/manifest.json"]
    if args.verify:
        require(result==json.loads(MANIFEST.read_text(encoding="utf8")),"Manifest mismatch")
    else:
        MANIFEST.write_bytes((json.dumps(result,indent=2)+"\n").encode("utf8"))
        with ZipFile(ZIP,"w") as z:
            for name in names:
                info=ZipInfo(name,(2026,12,31,0,0,0))
                info.create_system=3
                info.external_attr=0o100644 << 16
                z.writestr(info,data(name),compress_type=ZIP_DEFLATED,compresslevel=9)
    # Compare the archived bytes with the working files even in verification-only mode.
    if ZIP.exists():
        with ZipFile(ZIP) as z:
            require(sorted(z.namelist())==sorted(names),"Archive inventory")
            for name in names:
                require(z.read(name)==data(name),"Archive mismatch in "+name)
    print(len(names),"files including manifest. Local links checked.")


if __name__=="__main__":
    main()
