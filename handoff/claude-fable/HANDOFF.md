# Research handoff for Claude Fable

## Definitions and notation

A **study** is one of the five investigations listed below. A **book** is its high school or graduate edition. An **example** has one numerical problem and six independent implementations. A **symbol** is a complete mathematical name, including font, accents and descriptive subscripts. A **component index** selects a direction or entry of an object. A **bound index** belongs to a particular sum or integral. A **program identifier** is local to its program. A **register** records the intended meanings. A **match** is a possible occurrence located by software. A match alone establishes neither meaning nor correctness.

A **commit** is a saved repository state identified by Git. The **baseline** is the scientific revision before this handoff. A **working tree** is the set of files checked out on disk. All paths below start at its top level. Markdown is the editable book text. LaTeX is the typesetting source. TikZ describes vector drawings. A PDF is a fixed-layout document. A CSV is a table with comma-separated columns. A ZIP is an archive containing copies of files. The program in this folder checks that the handoff retains the baseline and can export the complete committed files without hidden local work.

The **3+1** setting has three spatial dimensions and one time dimension. A **metric** determines spacetime intervals. An **inertial frame** is freely falling and nonrotating. The strong form of **Mach's principle** being tested asks whether specified matter data determine inertial geometry up to descriptions related by a coordinate change. A **trapped surface** has two future light fronts whose areas initially decrease everywhere. A **no-go theorem** proves an exclusion under stated hypotheses. A missing hypothesis limits that proof's applicability. A **fermion** obeys an exclusion rule allowing at most one particle in a given state. A **spinor** describes quantum amplitudes that change sign under a full turn of the axes. A **tidal effect** is relative acceleration per unit separation of neighboring freely falling bodies.

## Starting point

The scientific baseline is [42a59d53545a1dcd65ba1b189e6e77ea2ddaf1bd](https://github.com/once-ere/gemini-nogo/commit/42a59d53545a1dcd65ba1b189e6e77ea2ddaf1bd). The handoff commit adds this folder and refreshes the line index to include it. Use the [user instructions](README.md) to verify both in a clean checkout before editing anything. The exported snapshot omits Git history, configuration, temporary builds and credentials stored outside the tracked files.

The user's request is an occurrence-by-occurrence **manual** review. Define every uncommon term and symbol before use in each document. Give every physical symbol one meaning across studies. Explain symbols where readers need them, including the guides and drawing sheets. Preserve both educational levels. The user wants all non-ignored changes and compiled PDFs on the main branch following verification. Confirm the current user's scope before any new publication or external transfer.

## Scientific boundaries

The instruction named I1 asks for strong Mach determination, a test of hypotheses of five theorems, gravitational attraction and trapped surfaces. Matter reconstruction in the dust study is conditional on its specified data, binding law and initial motion. Allowing shell turn times to change tests the uniqueness claim. A formal trapping time can lie outside the allowed interval. Radial stretching can accompany volume focusing. Neither a local tide nor one sign of a light front suffices to diagnose trapping.

Coleman–Mandula and Haag–Łopuszański–Sohnius rely on assumptions about particle scattering and symmetries. Weinberg–Witten uses particular momentum states and transformation laws for a current or stress tensor. Haag's theorem concerns the relation between field representations under specific spacetime and vacuum assumptions. Nielsen–Ninomiya concerns a discretized fermion operator. Check that operator separately. The project supplies model calculations and conditional results. It establishes neither a universal escape from the five results nor a fundamental theory of quantum gravity or a dynamical account of why one reading occurs in a single experiment.

| Subject | Book sources relative to the repository root | What to distinguish |
|---|---|---|
| Twisted space | [Graduate](../../docs/technical.md) and [student](../../docs/guide.md) | Right cosets under left multiplication, tensor slots, frame vectors, energy levels and torsion |
| Returning light | [Graduate](../../docs/echo/echo-technical.md) and [student](../../docs/echo/echo-guide.md) | Examples 01–05. Time along the unit map, proper clock time, size at emission, size at reception, transfer probability |
| Spherical dust | [Graduate](../../docs/mach/mach-technical.md) and [student](../../docs/mach/mach-guide.md) | Examples 06–10 and 24–25. Mass per radian, enclosed gravitational mass, both light fronts and the domain of each crossing |
| Scalar clock | [Graduate](../../docs/clock/clock-technical.md) and [student](../../docs/clock/clock-guide.md) | Examples 11–16. Clock reading, phase, interference contrast, fermion removal and energy per unit momentum |
| Tidal measurement | [Graduate](../../docs/tidal/tidal-technical.md) and [student](../../docs/tidal/tidal-guide.md) | Examples 17–23. Force on each device, conditional readings, averages over all readings, loss exponent and energy |

## Evidence and limits

* The [review](../../docs/terminology-review.md) explains concrete decisions and one numerical reading per example. The [register](../../docs/symbols.csv) has 638 names. The [historical table](../../docs/symbol-changes.csv) preserves the earlier 626 names. Preserve the original columns as historical evidence.
* The [formula table](../../docs/formula-pairs.csv) covers 3,916 mathematical expressions or display lines with 7,742 recognized name matches, including figures. Its last two columns pair each sorted name with the line of its first introductory appearance. The [location index](../../docs/symbol-locations.csv) includes text and program candidates. Repeated line numbers record repeated matches. Neither table is a signed manual review log.
* The recent pass recovered a fermion equation on lines 265–269 of the graduate clock source. Single dollar signs on separate lines hid it from both previous scans. It now uses the defined removal operator and second test state. PDF page 18 was inspected. The revised tests reject unmatched delimiters. Additional changes distinguish rates from totals and identify the curves in examples 06, 13, 14, 15, 17 and 22.
* All 150 implementation outputs were checked against their references. There are 4,578 records with 22,890 numerical fields. The largest measured absolute residual in the separate equation checks was about 0.000000000000142. The complete rebuild included 255 generated PDF paths. The two original PDFs are preserved as supplied. The five study archives contain 1,030 entries in total.
* **Open evidence gap.** The prior reviewer read the register, mathematical arguments, figure labels and calculation sections. Software checked many repeated headers, copies, pages and archive members. A separate manual decision on every occurrence in every file and rendered copy has not been recorded. Do not infer manual completion from passing tests. Never mark an unread occurrence as reviewed.

## Procedure for continuing the review

1. Record the starting commit. Run the handoff check before editing. For a complete file list use `git ls-files`. Inspect source lines and the physical argument together. Review prose, source comments, code expressions, output descriptions, alternate image text, axes, labels, formulas, original evidence and derived copies. Look outside the existing index for missed notation.
2. For each decision record the file, line or PDF page, occurrence within the line, exact spelling, intended object, introductory definition, reason and any correction. A useful reason checks the units, allowed inputs, sign, limiting case, matrix dimensions or what the program actually computes. Distinguish a question about meaning from two unrelated words with identical spelling. Keep historical text intact and discuss disagreements in editorial material.
3. Work from Markdown and drawing programs. Preserve each example's own code directory with python, c, rust, wolfram, maple and matlab below it. Each language needs commented source plus instructions.md and instructions.pdf. Use the same source for every reproduced definition. The guide generator takes its scientific descriptions from tools/manuals/definitions.py. Check each example's own README, code headers and standalone figure separately.
4. If algorithms change, build and run the affected implementations on the intended systems. The original setup used Python, Cargo for Rust, CMake and Clang under Ubuntu on Windows Subsystem for Linux 2, WolframScript, Maple 2025 and MATLAB R2025b. Do not replace an unavailable runtime with invented output. The [manuals maintainer guide](../../tools/manuals/README.md) contains the commands and separate Maple desktop procedure. Fresh mode requires actual local output files. A clone contains the reference tables.
5. Rebuild drawings and books **before** manuals. The manual publisher embeds the plot images. Then rebuild archives and check all copies. The baseline verifier is for an unmodified handoff. The individual commands below are the checks to use after edits.

## Rebuild order on the original Windows host

Run the following from the repository root in PowerShell with the project dependencies installed. Each command must succeed before advancing. The scientific checks use Python with SymPy, the packages in tools/manuals/requirements.txt, a LaTeX installation including pdfLaTeX and TikZ, and the PDF programs pdftotext and pdftoppm. This sequence regenerates the publication from reference data. It does not re-execute the six numerical implementations.

~~~powershell
python tools/edition.py --figures --pdf
python tools/projective/publish.py --figures --pdf
python tools/mach/publish.py --figures --pdf
python tools/clock/publish.py --figures --pdf
python tools/tidal/publish.py --figures --pdf
python tools/manuals/publish.py
python tools/manuals/publish.py --check
python tools/manuals/verify.py
python tools/manuals/symbol_audit.py
python tools/manuals/test_occurrences.py
python tools/manuals/identities.py
python tools/manuals/formula_pairs.py --write
python tools/manuals/occurrences.py --write
python tools/manuals/formula_pairs.py --check
python tools/manuals/occurrences.py --check
python tools/release.py --build
python tools/projective/package.py
python tools/mach/package.py
python tools/clock/package.py
python tools/tidal/package.py
python tools/manuals/audit_terms.py
git diff --check
git status --short
~~~

Review changes to the generated tables as well as to the underlying files. If a packaging step changes a source line, refresh the location index and check it again. Do not force-add ignored files. Keep external account details and tokens outside the repository.
