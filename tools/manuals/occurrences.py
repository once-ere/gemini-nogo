"""Index written symbols without treating every piece of matching text as a variable.

Use --write after edits, --check before release or a symbol to see the lines.
The printed index uses one-based line numbers, repeated for repeated hits.
"""
import argparse
import csv
from hashlib import sha256
from collections import Counter, defaultdict
from io import StringIO
from pathlib import Path
import re

from audit_terms import inventory
from definitions import science
from symbol_audit import END, ROOT, register

INDEX = ROOT / "docs/symbol-locations.csv"
NAMES = register()
WORD = re.compile(r"[A-Za-z][A-Za-z_0-9]*")
INLINE = re.compile(r"(?<!\\)\$([^\n$]+)(?<!\\)\$")
LANGUAGES = {".c", ".rs", ".py", ".m", ".mpl", ".wls"}
BUILD_INPUTS = {".toml", ".sh", ".lock"}
# These are forms used by the authors, after removing upright type. Match the
# full expression first. E.g., P_g with an RW superscript is the approximation.
# Each row starts with the register key. A tilde stands for an internal space.
FORMS = r"""
bar_E_frame \overline{E_frame}_i
bar_g \bar~g
bar_n \bar~n
bar_N_A \bar~N_A
bar_N_B \bar~N_B
rho_bar \bar\rho
mathbf_p_ref \mathbf~p_ref
x_space \mathbf~x_space
y_space \mathbf~y_space
mathbf_X_lab \mathbf~X_lab
mathcal_D_record \mathcal~D_record
mathcal_D_u_clock \mathcal~D_
mathcal_E_u_clock \mathcal~E_
mathcal_I_s \mathcal~I_s
mathfrak_so(3) \mathfrak{so}(3)
mathbb_RP \mathbb{RP}
mu_u_clock \mu_{u_clock}
gamma_n \gamma(n_ij)
gamma_ab \gamma^{ab} \gamma^{bc}
gamma_5 \gamma^5
gamma^a \gamma^{\hat~0} \gamma^a \gamma^b \gamma^d \gamma^0 \gamma^1 \gamma^2 \gamma^3 \gamma^\mu
gamma_grid \gamma_grid
sigma^mu \sigma^\mu \sigma^a
epsilon_alphabeta \epsilon_{\alpha\beta}
omega_muab \omega_{\mu~ab} \omega_{\mu~bc}
slash_nabla \not{\nabla}
dGamma d\Gamma
dOmega_sphere^2 d\Omega_sphere^2
P(delta_scan) P(\delta_scan)
P_minus_pointer P_-^{pointer}
P_g_RW P_g^{RW}
P_mu P_\mu P_a
P_m P_{m_ref}
E_m E_{m_ref}
Q_alpha Q_\alpha Q^I_\alpha Q^J_\beta
Z^IJ Z^{IJ}
J^mu J^\mu
T_Psi_ab T^\Psi T^{\Psi}
T_clock_ab T^{\phi_clock}
T^lambda_munu T^\lambda T_abc T^3 T^a T^i T_{a\nu\sigma}
T_ab T_{\mu\nu} T^{\mu\nu}
R_0i0j R_0i0j
R_ab R^a{}_b R^{ab}
R_abcd R^{abcd} R_ab{}^{cd} R_cd{}^{ef} R_ef{}^{ab}
E_ij E^i{}_j
C_abcd C^{abcd}
R_h R_{h_t}
D_Sigma D_\Sigma
C_epsilon C_\epsilon
H_max H_{\max}
a_min a_{\min}
U_edge U_{{edge},ij}
c_fermion c_{{fermion},i} c_{{fermion},j} c_{{fermion},k} c_{{fermion},Li} c_{{fermion},Rj}
Q_alpha \bar~Q_{\dot\beta~J} \bar~Q_{\dot\beta}
sigma^mu \sigma^\mu_{\alpha\dot\beta} \sigma^a_{\alpha\dot\beta}
X_lab \ddot{X}_lab
q_i q_j
D_epsilon D_\epsilon
H_mu H_\mu
S_epsilon S_\epsilon
lambda \lambda_\pm
d_lambda d_\lambda
h_perp h_\perp
K_perp K_\perp
g_star g_*
a_star a_*
eta_star \eta_*
n_plus n_+
n_minus n_-
k_plus k_+
k_minus k_-
theta_plus \theta_+
theta_minus \theta_-
p_plus p_+
p_minus p_-
r_s r_+ r_-
C_star C^*
delta_ij \delta_ij \delta_jk \delta^{ij} \delta^a{}_b \delta^I{}_J \delta^i_j
varphi(f) \varphi(
adj(i) adj(i)
star_y_space \star_
V_Phi V_\Phi
V_Psi_pair V_{\Psi_pair}
V_independent V_independent
e_a e_b e_0
E_n E_0
ds^2 ds^2
dV dV
H^1 H^1
L^1 L^1
L^2 L^2
pi_1 \pi_1
e^a e^a e^b e^0 e^1 e^2 e^3
E_frame E_frame
gamma_loss \gamma_loss
psi_0 \psi_0
rho_0 \rho_0
I_2 I_2
kappa_Cartan \kappa_Cartan
"""
# The two signs of an expression stand for two separate quantities.
PAIRS = {r"\theta_\pm": "theta", r"k_\pm": "k", r"\Omega_\pm": "Omega", r"V_\pm":"V"}
for prefix, label in (("E","shape"),("E","axial"),("p","in")):
    PAIRS[prefix + "_{{" + label + r"},\pm}"] = prefix + "_" + label

def variants():
    """Convert the TeX spellings to register keys, retaining compound arguments."""
    result = {}
    for row in FORMS.strip().splitlines():
        name, *spellings = row.split()
        if name not in NAMES:
            raise ValueError(name)
        for spelling in spellings:
            result[spelling.replace("~"," ")] = [name]
    for spelling, name in PAIRS.items():
        result[spelling] = [name+"_plus", name+"_minus"]
        for sign, word in (("+","plus"),("-","minus")):
            result[spelling.replace(r"\pm", sign)] = [name+"_"+word]
    # These forms explicitly include a second registered argument.
    for form, argument in [(r"P(\delta_scan)", "delta_scan"), (r"T^{\phi_clock}", "phi_clock"),
                           (r"\gamma(n_ij)", "n_ij"), (r"P_{m_ref}", "m_ref"),
                           (r"E_{m_ref}", "m_ref"), (r"\mu_{u_clock}", "u_clock")]:
        result[form].append(argument)
    result[r"d\Omega_sphere^2"].append("Omega_sphere")
    result[r"\ddot{X}_lab"].append("ddot")
    return result

ALIASES = variants()
SPECIAL = re.compile("|".join(
    (r"(?<![a-zA-Z_])" if k[0].isalpha() else "") + re.escape(k)
    for k in sorted(ALIASES, key=len, reverse=True)))
STYLE = re.compile(r"\\(mathbf|mathcal|mathbb|mathsf|mathfrak|boldsymbol)\s*\{?\\?([A-Za-z0-9]+)")
ATOM = re.compile(r"(\\[A-Za-z]+|[A-Za-z]|')(_[a-zA-Z0-9]+)?")

def math_names(expr, context=""):
    """Find TeX spellings. Exclude layout and index letters where recognizable."""
    # Lists of coordinate slots are not physical constants. A single letter
    # can also be a local label. Use the sentence, never the page number, to
    # distinguish those cases from an identical free symbol in another book.
    if expr in ("a,b,c,d", r"\mu,\nu", "i,j,k", "i,j", "I,J", "e,r", "d,r",
                r"\alpha,\dot\beta", "i=1,2,3", r"\rm anomaly"):
        return []
    if expr in ("L","H") and "integrability exponent" in context:
        return []
    if expr == "k" and "summing over" in context:
        return []
    if expr == "a" and ("coordinate number" in context or "two-form in direction" in context):
        return []
    if expr == "i" and context and "imaginary unit" not in context.lower():
        return []
    if expr == "j" and context and "orbital angular momentum" not in context:
        return []
    if expr == r"\nu" and "lattice momentum" in context:
        return []
    found = []
    s = re.sub(r"\\(?:begin|end|text|hbox)\{[^{}]*\}", " ", expr)
    s = s.replace(r"\operatorname{adj}(i)", " adj(i)")
    s = s.replace(r"\widehat{M}", " M").replace(r"\widehat M", " M")
    s = re.sub(r"\b([cg])_([12AB])(?=[A-Zg])", r"\1_\2 ", s)
    # Keep the imaginary unit even at the start of an exponent. An italic i
    # in the same position can instead be a contravariant component index.
    imaginary = r"\mathrm{i}"
    found.extend(["i"] * s.count(imaginary))
    s = s.replace(imaginary, " ")
    s = re.sub(r"\\(?:mathrm|operatorname)\{(\w+)\}", r"\1", s)
    s = re.sub(r"\\rm ([A-Za-z]+)", r"\1", s)
    # A comma inside these subscripts specifies an initial value or a
    # conditioned mean. It does not introduce the letters of a new variable.
    s = s.replace("R_{fall,0}", "R_fall").replace("z_{mean,+}", "z_mean")
    s = s.replace(r"T^i{}_{0j}", "T^i").replace(r"\delta^i{}_j", r"\delta_ij")
    if "bracket" in s:
        # In the Jacobi identity ell is a contracted spatial index.
        s = s.replace(r"\partial_\ell",r"\partial")
    if r"\rangle" in s:
        s = s.replace(r"|ij\rangle",r"|\rangle")
    s = re.sub(r"_(\d)(?=[A-Za-z])",r"_\1 ",s)
    # The TeX subscript after an unbraced underscore consists of a single
    # character. Separate adjacent operators in products such as C_iC_jC_k.
    s = re.sub(r"([_^][abcdijk])(?=[A-Z])", r"\1 ", s)
    s = s.replace(r"dV_{a^2h}", "dV {a^2h}")
    # A closing brace can be the only separator in a product, for instance
    # A_{dust}a. Never concatenate a subscript with the following factor.
    s = re.sub(r"_\{([A-Za-z0-9]+)\}(?=[A-Za-z0-9])", r"_\1 ", s)
    s = re.sub(r"_\{([A-Za-z0-9]+)\}", r"_\1", s)
    s = re.sub(r"\{(\\?[A-Za-z]+_[A-Za-z]+)\}(?=[A-Za-z0-9])", r"{\1} ", s)
    s = s.replace(r"\|_HS",r"\|").replace(r"\|_{HS}",r"\|")
    s = re.sub(r"\{(\\?[A-Za-z]+_[A-Za-z]+)\}_([+-])", r"{\1} \2", s)
    s = s.replace(r"P({\delta_scan})",r"P(\delta_scan)")
    s = s.replace(r"{\rho_state}_R",r"\rho_state")
    s = re.sub(r"\{p_fluid\}_[dr]", " p_fluid ", s)
    s = s.replace(r"_{\lambda\nu}", " ").replace(r"_{0j}", " ")
    s = re.sub(r"(?<![_^a-zA-Z])\{(\\?[A-Za-z]+_[A-Za-z]+)\}", r" \1 ", s)
    # A subscript in braces can be immediately followed by another factor.
    def special(m):
        found.extend(ALIASES[m[0]])
        return " "
    def styled(m):
        found.append(m[1]+"_"+m[2])
        return " "
    s = STYLE.sub(styled, SPECIAL.sub(special, s))
    # The letter after these operators or families is itself an argument.
    # Do this after matching compound names such as R_{h_t}.
    s = re.sub(r"(\\partial_[tr]|\\nabla_U|\\Box_g|\\Sigma_t|\\xi_t|(?<![\\\w])h_t)(?![A-Za-z])",
               lambda match: match[0].replace("_", " "), s)
    # In the clock quadrature the upper limit is a physical scale factor.
    # In the memory channel the summation label is the recorded sign.
    s = s.replace(r"\int_1^a", r"\int_1 {a}").replace(r"\sum_s", r"\sum s")
    # Remove leftover coordinate slots after recognizing the complete
    # tensor. The same letters can denote real inputs in other formulas.
    s = re.sub(r"_\{\\mu (?:ab|ba|bc)\}", " ", s)
    s = re.sub(r"[_^]\{(?:\\(?:mu|nu|rho|sigma|lambda|ell)|[a-dijk]){2,}\}", " ", s)
    s = s.replace(r"{}_{A}", "").replace(r"{}_A", "").replace("^A", "")
    s = s.replace("Dom(",r"\Dom(")
    s = re.sub(r"(?<![A-Za-z_])(?:tr|diag|Re|Vol|Ric|div|ren|spin|excited|ground|HS|TT|RW|pointer|memory|SU|SO|Hom|arsinh)(?![A-Za-z])"," ",s)
    # An index bound by an operator, the position of an entry in a tensor
    # and a free physical quantity are distinct. Retain unresolved homographs
    # as search candidates, not evidence that those quantities are present.
    for match in ATOM.finditer(s):
        token, suffix = match.groups()
        base = token.lstrip("\\")
        if suffix:
            key = base + suffix
            if key in NAMES:
                found.append(key)
                continue
            if base in ("sigma","tau","C","J","c") and suffix[1] in "123ijk":
                if base == "c":
                    found.append("c_j")
                    continue
                found.append(base+"_i")
                continue
            if base in ("P","E") and suffix.startswith("_m"):
                found.append(base+"_m")
                continue
        if re.search(r"[_^]\{?[a-zA-Z]*$",s[:match.start()]) and base in (
                "a","b","c","d","i","j","k","mu","nu","lambda","I","J","alpha","beta"):
            continue
        found.append({"'":"prime","ge":"geq","le":"leq","cdots":"ldots"}.get(base,base))
    return [word for word in found if word in NAMES]


def scan(path):
    """Keep text matches separate. For example, C can name a programming language."""
    display = False
    fence = ""
    is_tex = path.suffix == ".tex"
    formula_kind = "typeset equation" if is_tex else "equation"
    for number, line in enumerate((ROOT/path).read_text(encoding="utf-8-sig").splitlines(),1):
        if path.suffix == ".md":
            # Shell variables such as $out and $cc are not math delimiters.
            marker = re.match(r"^\s*(\x60{3,}|~{3,})",line)
            if marker:
                fence = "" if fence == marker[1] else marker[1]
                continue
            line = re.sub(r"\x60[^\x60]*\x60"," ",line)
        if fence or path.suffix in BUILD_INPUTS or path.name == "CMakeLists.txt":
            yield number, "program match", [w for w in WORD.findall(line) if w in NAMES]
            continue
        if is_tex:
            # The book publisher wraps each display in a width check and
            # uses parenthesized inline TeX. TikZ labels retain dollar signs.
            if line.strip() in (r"\[\fitdisplay{", r"}\]"):
                display = not display
                continue
            line = line.replace(r"\(", "$").replace(r"\)", "$")
        if line.strip() == "$$":
            display = not display
            continue
        if display:
            yield number, formula_kind, math_names(line)
            continue
        if path.suffix in {".md",".tikz",".tex"} and not line.startswith("**PowerShell.**"):
            for expr in INLINE.finditer(line):
                yield number, formula_kind, math_names(expr[1], line)
            line = INLINE.sub(" ",line)
        if path.suffix == ".tikz" or (is_tex and path.name != "draw.tex"):
            continue
        if is_tex:
            if not line.startswith(r"\textbf{"):
                continue
            line = line.replace(r"\_", "_")
        kind = "text match"
        if path.suffix in LANGUAGES and not line.lstrip().startswith(("#","%","//","(*","/*")):
            kind = "program match"
        if path.suffix == ".md":
            line = re.sub(r"\]\([^)]+\)|https?://\S+"," ",line)
        # Omit the ordinary words "in" and "to" in English. The mathematical
        # relations are written as TeX commands and are recognized above.
        words = [word for word in WORD.findall(line) if word in NAMES and word not in ("in","to")]
        yield number, kind, words


def collect():
    """Read authoring inputs. Typeset copies and archive members are checked separately."""
    hits = defaultdict(list)
    for name in inventory():
        path = Path(name)
        if path.suffix not in LANGUAGES | BUILD_INPUTS | {".md",".txt",".tikz",".tex"} or path.name == "occurrences.py":
            continue
        for number,kind,words in scan(path):
            for word in words:
                hits[word,kind,name].append(number)
    return hits


def check_books(counts):
    """Require an opening occurrence for both body formulas and embedded drawings."""
    first = defaultdict(dict)
    quantities = defaultdict(Counter)
    for (word, kind, file), numbers in counts.items():
        if kind == "equation":
            first[file][word] = numbers[0]
        if "equation" in kind:
            quantities[file][word] += len(numbers)
    figures = {Path(path).stem: path for path in first if path.endswith(".tikz")}
    issues = []
    matched = books = 0
    for book in sorted((ROOT / "docs").rglob("*.md")):
        if not book.stem.endswith(("guide","technical")):
            continue
        name = book.relative_to(ROOT).as_posix()
        books += 1
        expected = quantities[name].copy()
        front, marker, body = book.read_text(encoding="utf8").partition(END)
        if not marker or not first[name]:
            issues.append(f"No identifiable definitions or formulas in {name}")
            continue
        end = front.count("\n") + 1
        introduced = {word for word, line in first[name].items() if line < end}
        for word in first[name].keys() - introduced:
            issues.append(f"{name}:{first[name][word]} check introduction of {word}")
        for stem in re.findall(r"figures/([\w-]+)\.png",body):
            # Some figures contain words and numerical ticks only.
            if stem in figures:
                expected.update(quantities[figures[stem]])
                for word in first[figures[stem]].keys() - introduced:
                    issues.append(f"{name} needs {word} for {stem}.tikz")
        typeset = quantities[book.with_suffix(".tex").relative_to(ROOT).as_posix()]
        if expected != typeset:
            issues.append(f"{name} missing in TeX {expected-typeset}, extra {typeset-expected}")
        matched += sum(expected.values())
    if books != 10:
        issues.append(f"Expected ten books, found {books}")
    if issues:
        raise SystemExit("\n".join(sorted(issues)))
    print(f"{matched} equation and figure matches agree by name and book in Markdown and TeX.")


def check_history():
    """Track the original names even when a duplicate is merged or a name changes."""
    with (ROOT / "docs/symbol-changes.csv").open(encoding="utf8", newline="") as stream:
        before = list(csv.reader(stream))[1:]
    if len(before) != 626 or len({row[0] for row in before}) != 626:
        raise SystemExit("The original list must have 626 distinct entries.")
    # Reproduce the comparison against 3cc7ff1 even in a shallow checkout.
    # The input uses LF between pairs so Git's newline conversion is harmless.
    original = "\n".join(old + "\t" + meaning for old, _, meaning, _ in before)
    if sha256(original.encode("utf8")).hexdigest() != "ee87e338ec7e5f7b077400a2f93d9f3711bc8a7936043f8832cb4c82b3f28ce1":
        raise SystemExit("The earlier names or meanings differ from the 3cc7ff1 register.")
    # The plain and calligraphic versions were the same memory channel.
    # All other baseline names still have distinct destinations.
    renames = {"D_record":"mathcal_D_record", "E_i":"E_frame",
               "g_A":"g_source", "g_B":"g_pointer", "gamma_4":"gamma_grid",
               "bar_E_i":"bar_E_frame", "P_n":"P_transfer"}
    for old, new, earlier, meaning in before:
        if not earlier or new != renames.get(old,old) or NAMES.get(new) != meaning:
            raise SystemExit(f"Review the mapping of {old} to {new}")
    print(f"626 original entries map to {len({row[1] for row in before})} distinct current names.")


def check_repeated_definitions():
    """Compare each copy to the example's reviewed explanations, ignoring line wrapping."""
    def compact(text):
        return "".join(text.split())

    total = 0
    for directory in sorted((ROOT / "examples").glob("[0-9][0-9]-*")):
        terms = science(int(directory.name[:2]))
        sheet = (directory/"figures/draw.tex").read_text(encoding="utf8")
        # Reverse only the escapes used by the drawing publisher. Keep signs,
        # decimal points, exponents and letter case significant.
        for escaped, literal in [(r"\_","_"),(r"\textasciicircum{}","^"),(r"\ensuremath{-}","-"),
                                 (r"\textless{}","<"),(r"\textgreater{}",">"),(r"\%","%")]:
            sheet = sheet.replace(escaped,literal)
        for title, meaning in terms:
            if title != "Reading the program" and meaning not in sheet:
                raise SystemExit(f"{directory.name} drawing differs at {title}")
        for file in (directory/"code").rglob("*"):
            if file.suffix not in LANGUAGES or "target" in file.parts:
                continue
            text = file.read_text(encoding="utf8").splitlines()
            header = compact(" ".join(re.sub(r"^(?:# |// |% |\(\* )| \*\)$","",line)
                                      for line in text[:55]))
            for title, meaning in terms:
                if title == "Reading the program" and file.name in ("plot.py","reversal.py"):
                    continue  # These auxiliary programs do not use the main program's locals.
                if compact(meaning) not in header:
                    raise SystemExit(f"{file} opening comment differs at {title}")
            total += 1
    if total != 176:
        raise SystemExit(f"Expected 150 calculations, 25 plot programs and one reversal. Found {total}.")
    print(f"Definitions agree in {total} source headers and 25 drawing sheets.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("symbol", nargs="?")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--equations", action="store_true", help="Show only formulas and diagram labels")
    args = parser.parse_args()
    if args.symbol and args.symbol not in NAMES:
        parser.error("Use a name from docs/symbols.csv")
    counts = collect()
    result = StringIO()
    writer = csv.writer(result,lineterminator="\n")
    writer.writerow(["symbol","context","source","matches","lines"])
    for (name,kind,file), hits in sorted(counts.items()):
        writer.writerow([name,kind,file,len(hits)," ".join(map(str,hits))])
        if name == args.symbol and (not args.equations or "equation" in kind):
            source = (ROOT/file).read_text(encoding="utf-8-sig").splitlines()
            for line in sorted(set(hits)):
                print(f"{file}:{line} [{kind}] {source[line-1]}")
    if args.write or args.check:
        check_history()
        check_books(counts)
        check_repeated_definitions()
    if args.write:
        INDEX.write_text(result.getvalue(),encoding="utf8")
    if args.check and result.getvalue() != INDEX.read_text(encoding="utf8"):
        raise SystemExit("Source locations changed. Review the differences and regenerate the index.")
    missing = NAMES.keys() - {word for word,_,_ in counts}
    print(f"{len(NAMES)-len(missing)} of {len(NAMES)} spellings located.")
    if missing:
        raise SystemExit("Unlocated spellings: " + ", ".join(sorted(missing)))


if __name__ == "__main__":
    main()
