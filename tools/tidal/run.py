"""Windows build driver. Each example is a separate executable in each language."""
from pathlib import Path
import subprocess
import sys
import argparse
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parents[2]
BUILD=ROOT/"build/tidal"
TASKS={"17-mode":"mode","18-instrument":"instrument","19-memory":"memory","20-exchange":"exchange","21-distance":"distance","22-cutoff":"cutoff","23-pulse":"pulse"}
MAPLE=Path(r"C:\Program Files\Maple 2025\bin.X86_64_WINDOWS")
WL=r"C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe"
MATLAB=r"D:\Program Files\MATLAB\R2025b\bin\matlab.exe"


# Raise on a failing exit code before a partial table can be mistaken for a complete build.
def run(*cmd, cwd=ROOT, output=None):
    result=subprocess.run(cmd, cwd=cwd, check=True, stdout=subprocess.PIPE if output else None)
    if output:
        output.write_bytes(result.stdout)


# Build a Maple desktop worksheet with absolute paths for this checkout. The desktop and CLI tables have separate names so they can be compared.
def worksheet():
    commands=[]
    for task in TASKS:
        path=(ROOT/"examples"/task/"code/maple/main.mpl").as_posix()
        result=(BUILD/task/"maplew.csv").as_posix()
        commands.append(f'destination := "{result}": read "{path}":')
    expr=escape(" ".join(commands))
    doc=f"""<?xml version="1.0" encoding="UTF-8"?>
<Worksheet>
<Version major="2025" minor="0"></Version>
<Styles><Font name="Maple Input" executable="true" family="Courier New" size="12" foreground="[160,40,24]"/></Styles>
<Text-field style="Title" layout="Title">Seven examples of quantized gravity and measurement</Text-field>
<Text-field style="Normal" layout="Normal">Execute the worksheet to read each separate Maple file and write seven distinct CSV files under build/tidal.</Text-field>
<Group labelreference="L1" drawlabel="true"><Input>
<Text-field prompt="&gt; " style="Maple Input" layout="Normal">{expr}</Text-field>
</Input></Group>
</Worksheet>"""
    target=BUILD/"TidalExamples.mw"
    target.write_text(doc,encoding="utf-8")
    run(MAPLE/"maplew.exe",target)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("languages",nargs="*",help="python rust c wolfram maple matlab worksheet")
    languages=ap.parse_args().languages or ["python","rust","c","wolfram","maple","matlab","worksheet"]
    if not set(languages) <= set("python rust c wolfram maple matlab worksheet".split()):
        ap.error("unknown language")
    # Queue all MATLAB calls for one session. Each function has its own input grid and output path.
    batch=[]
    for task,program in TASKS.items():
        base=ROOT/"examples"/task/"code"
        out=BUILD/task
        out.mkdir(parents=True,exist_ok=True)
        print(task,flush=True)
        if "python" in languages:
            run(sys.executable,base/"python/main.py",output=out/"python.csv")
        # Check formatting and invariants before using the optimized executable to export numbers.
        if "rust" in languages:
            run("cargo","fmt","--check",cwd=base/"rust")
            run("cargo","test","--locked","--offline",cwd=base/"rust")
            run("cargo","build","--locked","--offline","--release",cwd=base/"rust")
            run(base/f"rust/target/release/tidal-{program}.exe",output=out/"rust.csv")
        if "wolfram" in languages:
            run(WL,"-file",base/"wolfram/main.wls",cwd=out)
        if "maple" in languages:
            run(MAPLE/"cmaple.exe","-q",base/"maple/main.mpl",cwd=out)
            expected = (33,33,41,25,33,33,31)[int(task[:2])-17]
            if len((out/"maple.csv").read_text(encoding="ascii").splitlines()) != expected:
                raise RuntimeError("Incomplete Maple output in "+task)
        if "matlab" in languages:
            batch.append(f"addpath('examples/{task}/code/matlab');tidal_{program}('build/tidal/{task}/matlab.csv')")
    if batch:
        run(MATLAB,"-batch",";".join(batch))
    # C runs inside Ubuntu on WSL2. The Windows and Linux drivers see the same build folder.
    if "c" in languages:
        run("wsl.exe","-d","Ubuntu-24.04","--","sh","tools/tidal/build-c.sh")
    if "worksheet" in languages:
        worksheet()


if __name__=="__main__":
    main()
