"""Open a new Maple 2025 worksheet for verifying all 25 desktop calculations."""
import argparse
from pathlib import Path
import subprocess
from xml.sax.saxutils import escape

from recipes import ROOT, Guide, examples

MAPLE = Path(r"C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe")


def practice_groups():
    """Run the individual guide inputs, with fresh symbols for each example."""
    groups = []
    for example in examples():
        guide = Guide(example, "maple")
        (guide.path / guide.work).mkdir(parents=True, exist_ok=True)
        # This is the same line PowerShell prints in the local guide. Keep it
        # separate from the versioned manuals, since the path varies by clone.
        folder = f'currentdir("{guide.path.as_posix()}"):'
        commands, = [code for _, _, language, code in guide.steps if language == "maple"]
        line = escape(" ".join(["restart:", folder, *commands.splitlines()]))
        groups.append(f'<Group labelreference="L{example.key}" drawlabel="true"><Input>'
                      f'<Text-field prompt="&gt; " style="Maple Input" layout="Normal">{line}</Text-field>'
                      '</Input></Group>')
    return "\n".join(groups)


def batch_group(build, cases):
    """Use absolute paths to keep the study runs independent of practice files."""
    commands = []
    for case in cases:
        n = int(case.name[:2])
        edition = "projective" if n <= 5 else "mach" if n <= 10 or n >= 24 else "clock" if n <= 16 else "tidal"
        folder = ROOT / "build" / edition / case.name
        folder.mkdir(parents=True, exist_ok=True)
        source = case / "code/maple/main.mpl"
        # Start each study with unbound dummy variables for symbolic calculus.
        # The worksheet has its own new session. Do not restart any other worksheet.
        if n in (1, 6, 11, 17):
            commands.append("unassign('u','x','y','z','j','i'):")
        commands.append(f'destination := "{folder.as_posix()}/maplew.csv":')
        commands.append(f'read "{source.as_posix()}":')
    # Use a short, visible input line. The generated file beside the worksheet
    # contains only destination assignments and reads of the commented sources.
    runner = build / "desktop.mpl"
    runner.write_text("\n".join(commands) + "\n", encoding="utf-8")
    expr = escape(f'read "{runner.as_posix()}":')
    return ('<Group labelreference="L1" drawlabel="true"><Input>'
            f'<Text-field prompt="&gt; " style="Maple Input" layout="Normal">{expr}</Text-field>'
            '</Input></Group>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--practice", action="store_true",
                        help="Use the local guide commands and write build/practice tables.")
    args = parser.parse_args()
    # Keep machine-dependent absolute paths out of the versioned sources.
    build = ROOT / "build" / "manuals"
    build.mkdir(parents=True, exist_ok=True)
    cases = sorted((ROOT / "examples").glob("[0-9][0-9]-*"))
    if len(cases) != 25:
        raise ValueError("Run the combined worksheet from the full repository")
    if args.practice:
        sheet = build / "PracticeExamples.mw"
        groups = practice_groups()
        location = "build/practice"
    else:
        sheet = build / "CommentedExamples.mw"
        groups = batch_group(build, cases)
        location = "the study folders in build"
    sheet.write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<Worksheet>
<Version major="2025" minor="0"></Version>
<Styles><Font name="Maple Input" executable="true" family="Courier New" size="12" foreground="[160,40,24]"/></Styles>
<Text-field style="Title" layout="Title">Verify the 25 commented Maple examples</Text-field>
<Text-field style="Normal" layout="Normal">Choose Execute Worksheet in this new worksheet. Expect 25 completion lines ending with 17 cases. Results go into {location}.</Text-field>
{groups}
</Worksheet>""", encoding="utf-8")
    subprocess.run([MAPLE, sheet], check=True)


if __name__ == "__main__":
    main()
