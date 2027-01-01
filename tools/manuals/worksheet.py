"""Open a new Maple 2025 worksheet for verifying all 23 desktop calculations."""
from pathlib import Path
import subprocess
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
MAPLE = Path(r"C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe")


def main():
    # Keep machine-dependent absolute paths out of the versioned sources.
    build = ROOT / "build" / "manuals"
    build.mkdir(parents=True, exist_ok=True)
    commands = []
    examples = sorted((ROOT / "examples").glob("[0-9][0-9]-*"))
    if len(examples) != 23:
        raise ValueError("Run the combined worksheet from the full repository")
    for case in examples:
        n = int(case.name[:2])
        edition = "projective" if n <= 5 else "mach" if n <= 10 else "clock" if n <= 16 else "tidal"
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
    sheet = build / "CommentedExamples.mw"
    sheet.write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<Worksheet>
<Version major="2025" minor="0"></Version>
<Styles><Font name="Maple Input" executable="true" family="Courier New" size="12" foreground="[160,40,24]"/></Styles>
<Text-field style="Title" layout="Title">Verify the 23 commented Maple examples</Text-field>
<Text-field style="Normal" layout="Normal">Execute this input once in a fresh worksheet. Look for 23 completion lines, ending with E23. Desktop results go into build under each study.</Text-field>
<Group labelreference="L1" drawlabel="true"><Input>
<Text-field prompt="&gt; " style="Maple Input" layout="Normal">{expr}</Text-field>
</Input></Group>
</Worksheet>""", encoding="utf-8")
    subprocess.run([MAPLE, sheet], check=True)


if __name__ == "__main__":
    main()
