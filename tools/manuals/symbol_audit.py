"""Compare book notation and example definitions with the shared symbol register.

A symbol here is a written name, including significant typeface and descriptive
qualifiers. Tensor components share their tensor's definition. A check of
spelling and placement cannot decide what a mathematical derivation means.
"""
import csv
from pathlib import Path
import re

from definitions import science

ROOT = Path(__file__).resolve().parents[2]
END = "<!-- End definitions -->"
MATH = re.compile(r"\$\$(.*?)\$\$|\$([^\n$]+)\$", re.S)
# Plain text, alignment environments and line breaks are not variables.
TEXT = re.compile(r"\\(?:begin|end|text|textrm|hbox|operatorname)\{[^{}]*\}|\\\\")
# The name of the underlying tensor is shared across component indices.
# Keep typefaces distinct, e.g. the quadrupole and the charge operator.
TOKEN = re.compile(
    r"\\(mathcal|mathbf|mathbb|boldsymbol|mathfrak|mathsf)\s*\{?\\?([A-Za-z0-9]+)"
    r"|\\([A-Za-z]+)|([A-Za-z])"
)
SUBSCRIPT = re.compile(r"_\{\\(?:mathrm\{|rm )([a-zA-Z]{2,})\}")
PLAIN = re.compile(r"\b[A-Za-z]+_[A-Za-z0-9]+\b")
# These commands affect layout, enclose arguments, or separate lines.
LAYOUT = set("left right quad qquad big frac tfrac".split())
# Written alternatives for the same relation use a single introductory key.
EQUIVALENT = {"ge": "geq", "le": "leq", "cdots": "ldots"}


def register(path=ROOT / "docs/symbols.csv"):
    """Reject repeated identifiers, even when their two descriptions agree."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader) != ["symbol", "meaning"]:
            raise ValueError("Expected symbol and meaning columns")
        result = {}
        for number, (name, meaning) in enumerate(reader, 2):
            if name != name.strip() or not name or not meaning.strip() or name in result:
                raise ValueError(f"{path}:{number} repeated or incomplete symbol {name}")
            result[name] = meaning
    return result


def tokens(text):
    """Read both inline and displayed mathematics and retain source line numbers."""
    for expression in MATH.finditer(text):
        start = text.count("\n", 0, expression.start()) + 1
        formula = TEXT.sub(" ", expression[1] or expression[2])
        for offset, line in enumerate(formula.splitlines()):
            # Unwrap typographic subscript delimiters after recording the
            # full qualified name. Do not treat its letters as new variables.
            line = re.sub(r"\\mathrm\{([a-zA-Z]+)\}", r"\\rm \1", line)
            for match in TOKEN.finditer(line):
                font, styled, command, letter = match.groups()
                if command in LAYOUT or command == "rm":
                    continue
                if letter and re.search(r"\\rm [a-zA-Z]*$", line[:match.start()]):
                    continue
                name = font + "_" + styled if font else command or letter
                subscript = SUBSCRIPT.match(line, match.end())
                if subscript and name != "rangle":
                    name += "_" + subscript[1]
                yield EQUIVALENT.get(name, name), start + offset


# Each pair separates two expressions with a real physical difference.
# The test requires the intended relation, as well as the local vocabulary.
FORMULAS = {
    "technical": (
        r"\xi_{t+T_{\rm lap}}", r"\sum_{N_{\rm shell}={N_{\rm shell}}_0}",
        r"(-1)^{h_{\rm corner}}", r"\widehat{F_{\rm map}}_{p_{\rm point}}",
        r"H_{\rm Dirac}(m_{\rm fermion})", r"\theta_{\rm frame}^1",
        r"\Gamma_{\rm conn}", r"\mathcal N(x_{\rm event})",
        r"\star_{\mathbf y_{\rm space}}", r"\mathrm{i}{p_{\rm ref}}_i",
        r"x y_{\rm ref}-y x_{\rm ref}", r"P_{m_{\rm ref}}",
    ),
    "echo-technical": (
        r"c_{{\rm fermion},j}", r"D_\epsilon", r"U_a U_b",
        r"{P_{\rm occupied}}_j=", r"dt_r/dt_e=a_{\rm return}/a_{\rm launch}",
    ),
    "mach-technical": (
        r"d{\theta_{\rm ray}}/d{\lambda_{\rm ray}}", r"{k_{\rm ray}}^a",
        r"j\in\operatorname{adj}(i)", r"B_{\rm turn}=-2",
        r"\Delta_{\rm window}", r"\lambda_{\mathrm{spin}}",
    ),
    "clock-technical": (
        # A lone letter here would reuse the scale factor or the metric.
        r"\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I",
        r"\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})\}=0",
        r"H_{\rm mix}=2I", r"\alpha_{\rm rot}(\xi_{\rm phase})",
        r"B_{\rm obs}", r"\Pr(E_{\rm effect})", r"\rho_{\rm anomaly}",
        r"E_{\rm Euler}", r"\omega_{\rm average}(u_{\rm clock})",
    ),
    "tidal-technical": (
        r"g_{\rm source} Z_{\rm source}+g_{\rm pointer} Z_{\rm pointer}", r"p_{{\rm in},+}p_{{\rm in},-}",
        r"\Omega_{\rm copy} P_-^{\rm pointer}", r"\ddot{X}_{\rm lab}^i=-E^i{}_jX_{\rm lab}^j",
        r"\operatorname{Dom}(q_{\rm stable})", r"D_{\rm disp}\!",
        r"H_{\rm matter}\otimes I+I\otimes H_{\rm field}",
        r"\delta_{\rm Dirac}(\nu-\omega)", r"\operatorname{Dom}((H_{\rm base}",
    ),
}


def book_errors(text, stem):
    """Require a local introduction even if another book defines the same name."""
    front, marker, body = text.partition(END)
    if not marker:
        return ["Missing boundary after opening definitions"]
    introduced = {word for word, _ in tokens(front)}
    errors = []
    # TeX attaches a subscript to the base unless the whole exponent
    # is grouped. Looking up the variable names alone cannot catch this.
    if r"\exp(x_{\rm scalar})=e^{x_{\rm scalar}}" not in front:
        errors.append("Check the exponent in the definition of exp")
    # A prime denotes differentiation. A second input has a physical name.
    # Inspect formulas only, so names and possessives in prose stay intact.
    for expression in MATH.finditer(text):
        formula = expression[1] or expression[2]
        if re.search(r"(?:[fpvxyz]|\\psi|\\nu|ij|m|force\}\}\}?|state\}\})'", formula):
            errors.append(f"Check the prime on line {text.count(chr(10), 0, expression.start()) + 1}")
        if r"\simeq" in formula and re.search(r"\\simeq\s*[0-9]", formula):
            errors.append("Use the numerical approximation sign for a calculation")
    for word, number in tokens(body):
        if word not in introduced:
            errors.append(f"{number + front.count(chr(10))} missing introduction for {word}")
            introduced.add(word)  # report the first occurrence
    for relation in FORMULAS.get(stem, ()):
        if relation not in body:
            errors.append("Check the physical relation " + relation)
    # An expression can have a valid introductory definition yet use the
    # wrong quantity in this particular study. Reject known substitutions.
    forbidden = {
        "technical": (r"\xi_{t+T}", r"\mathsf T_{\rm lap}", r"Here $\sigma$", r"\theta^1"),
        "echo-technical": ("p_j=", "a_r/a_e"),
        "mach-technical": (r"j\sim i", r"q\sim-q"),
        "clock-technical": (r"\Pr(E)", r"\omega_0", r"\partial_\theta", r"\rho_A"),
        "tidal-technical": (
            r"\rangle_B", "Z_A", "Z_B", "X_A", "D(q_", r"\sqrt{p_+p_-}",
            r"{H_{\mathrm{energy}}}_m", r"\delta(\nu-\omega)",
        ),
    }
    for mistaken in forbidden.get(stem, ()):
        if mistaken in body:
            errors.append("Ambiguous expression " + mistaken)
    return errors


def check():
    """Collect diagnostics for all study volumes and the 25 sets of example notes."""
    symbols = register()
    errors = []
    for name in FORMULAS:
        for stem in (name, name.replace("technical", "guide")):
            path, = (ROOT / "docs").rglob(stem + ".md")
            text = path.read_text(encoding="utf8")
            errors.extend(f"{path.name} {e}" for e in book_errors(text, stem))
    for number in range(1, 26):
        folder, = (ROOT / "examples").glob(f"{number:02d}-*")
        title = (folder / "README.md").read_text(encoding="utf8")
        opening, marker, body = title.partition("## Main text")
        if not marker:
            errors.append(f"{folder.name} missing start of main text")
        # Example introductions use ordinary type for the same qualified
        # quantities that appear in typeset equations later in the file.
        local = set(PLAIN.findall(opening))
        for word, number_in_body in tokens(body):
            if "_" in word and word not in local:
                line = opening.count("\n") + number_in_body
                errors.append(f"{folder.name}/README.md:{line} undefined {word}")
        for label, description in science(number):
            if label not in opening or description not in opening:
                errors.append(f"{folder.name} missing or changed definition of {label}")
            missing = set(PLAIN.findall(description)) - symbols.keys()
            if missing:
                errors.append(f"{folder.name} unregistered names {sorted(missing)}")
    cases = Path(__file__).with_name("cases.txt").read_text(encoding="utf8")
    for name in sorted(set(PLAIN.findall(cases)) - symbols.keys()):
        errors.append("Unregistered example name " + name)
    return errors


if __name__ == "__main__":
    diagnostics = check()
    if diagnostics:
        raise SystemExit("\n".join(diagnostics))
    print(f"PASS. {len(register())} unique names, ten books and 25 example introductions.")
