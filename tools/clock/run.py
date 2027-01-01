"""Windows build driver. Each example is a separate executable in each language."""
from pathlib import Path
import subprocess
import sys
import argparse
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parents[2]
BUILD=ROOT/"build/clock"
TASKS={"11-particle":"particle","12-pairs":"pairs","13-energy":"energy","14-radiation":"radiation","15-expansion":"expansion","16-visibility":"visibility"}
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
<Text-field style="Title" layout="Title">Six examples of quantum coherence and gravity</Text-field>
<Text-field style="Normal" layout="Normal">Execute the worksheet to read each separate Maple file and write six distinct CSV files under build/clock.</Text-field>
<Group labelreference="L1" drawlabel="true"><Input>
<Text-field prompt="&gt; " style="Maple Input" layout="Normal">{expr}</Text-field>
</Input></Group>
</Worksheet>"""
    target=BUILD/"ClockExamples.mw"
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
            run(base/f"rust/target/release/clock-{program}.exe",output=out/"rust.csv")
        if "wolfram" in languages:
            run(WL,"-file",base/"wolfram/main.wls",cwd=out)
        if "maple" in languages:
            run(MAPLE/"cmaple.exe","-q",base/"maple/main.mpl",cwd=out)
        if "matlab" in languages:
            batch.append(f"addpath('examples/{task}/code/matlab');clock_{program}('build/clock/{task}/matlab.csv')")
    if batch:
        run(MATLAB,"-batch",";".join(batch))
    # C runs inside Ubuntu on WSL2. The Windows and Linux drivers see the same build folder.
    if "c" in languages:
        run("wsl.exe","-d","Ubuntu-24.04","--","sh","tools/clock/build-c.sh")
    if "worksheet" in languages:
        worksheet()


if __name__=="__main__":
    main()
