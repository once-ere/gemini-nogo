# Provenance and reproduction of the tagged dust study

**31 December 2026** · [Graduate text](mach-technical.md) · [Student text](mach-guide.md) · [Numerical experiments](../../examples/MACH.md) · [Results](../../examples/mach-comparison.txt) · [Content hashes](manifest.json)

## Origin of the claims

OpenAI Codex prepared the model, proofs, illustrations and software at the user's request. The [original audit](https://github.com/once-ere/gemini-nogo/blob/3cbdf93c36b78ffdbd1dfdf84602face7bddf445/PROVENANCE.md) distinguishes two Google AI Mode responses. The [earlier projective study](https://github.com/once-ere/gemini-nogo/tree/701cc6ab2fba1896380f711f2c9290f88cb4e5d1) fixed spatial shape and reconstructed a homogeneous expansion history. This edition changes the source model, retains the projective option and uses the original audit's strong criterion of inertial determination. No statement is attributed to a reconstructed or unavailable Gemini conversation.

The inhomogeneous solution uses known spherical dust metrics. The selection by composition, the global rules, and their joint application to these five tests are proposed here. This is a theoretical study with no observational fit, external peer review or claim of priority. No numerical agreement can establish that the extra laws are true.

| Item | Evidence and limits | Graduate pages |
|---|---|---|
| Material census and spatial identification | One or two sets of tagged layers. Smooth closure, spherical action and absence of extra sheets are laws. An equivariant boundary pairing yields projective space. | 2 |
| Selection of a dust solution | The [Lemaître–Tolman equations](https://arxiv.org/abs/gr-qc/0106096) admit arbitrary free profiles. We fix the energy by composition and the relative phase by a common time of rest. The spatial constraint is checked separately. | 3–4 |
| Regularity | The scale across the turn is computed before taking its limit. Compare [Nájera and Sussman](https://arxiv.org/abs/1804.06944). The time domain is the common regular interval. It need not be a maximal extension. | 4 |
| Mach criterion | A complete census fixes the classical geometry in this theory. Empty spacetime is excluded. [Bičák, Katz and Lynden-Bell](https://arxiv.org/abs/0803.4106) discuss data choices. [Schmid](https://arxiv.org/abs/0806.2085) studies the distinct test involving dragging by currents. | 2–5 |
| Attraction | The tidal eigenvalues come from comoving separations. Their trace gives the focusing term. Holding total rest mass fixed while changing the count profile can reverse the radial tide. | 6–7 |
| Trapping | The [invariant mass test](https://arxiv.org/abs/gr-qc/9408002) agrees with both computed area rates. Signature and orientation are derived for the specified profile. No global event horizon is inferred. | 8–9 |
| Quantum field | The Dirac probe uses [free field quantization](https://arxiv.org/abs/1505.04298) and [Hadamard existence](https://arxiv.org/abs/2004.03300). Spin convention and choice of state are distinct from classical gravitational data. The probe does not source gravity. | 10 |
| Five no-go arguments | The intrinsic clock rules out global boosts and time shifts. The selected graph stencil explicitly breaks ordinary chiral symmetry. Technical references T1–T7 identify the formulations. The result concerns those hypotheses and gives no theorem counterexample. | 11–14, 17 |

## What was run on this computer

Each [numbered example](../../examples/MACH.md) has its own six source directories inside `code/`. Programs compute their own numbers, without reading the results of another language. The common driver invokes them and the independent checker reads their records. The 30 output tables contain 17 + 17 + 27 + 33 + 32 rows per language. A separately run Maple desktop copy is compared before archiving one Maple table per example.

| Runtime or tool | Local record |
|---|---|
| CPython 3.14.5 on Windows | Standard library for the programs and drawing scripts. The independent verifier uses mpmath 1.3.0. |
| Rust with Cargo 1.100.1 | Formatting check, locked offline tests and release builds of five independent crates, each with its own Cargo.toml, Cargo.lock and src/main.rs. |
| C17 under WSL2 | Ubuntu 24.04, CMake 3.28.3 and Clang 20.1.2. Strict warnings and five passing CTest runs. The checker validates every emitted field. |
| WolframScript, kernel 15.0.1 | One Wolfram Language source per example with numerical conversion for CSV. |
| Maple 2025.1, build 1932578 | Both the desktop worksheet with maplew.exe and command-line cmaple.exe ran all five files. The desktop and batch CSVs agreed byte for byte. |
| MATLAB R2025b, 25.2.0.2998904 | Five functions evaluated with MATLAB batch mode. |
| MiKTeX 26.5, pdfTeX 1.40.29, Poppler 26.11.0 | Separate figure builds, two passes on each book, PDF page counts and link checks. All pages were rendered for visual inspection. Shell escape was disabled. |

The C driver uses the previously staged Ubuntu Clang 20 packages under the ignored build directory when present. On a standard Ubuntu installation it uses Clang from the search path or the CC variable. The compiler, libraries, proprietary environments and licenses are external prerequisites. [The earlier environment record](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) includes the local Clang setup. The driver records the Windows executable paths used for this edition.

## Repeat the checks

From the repository root or a clean extraction, install the pinned numerical dependency and check the existing records. Python 3.10 or later is required. The package check additionally uses Poppler's pdfinfo.

```sh
python -m pip install -r tools/mach/requirements.txt
python tools/mach/check.py
python tools/mach/package.py --verify
```

The [verifier](../../tools/mach/check.py) rejects extra or missing rows, incorrect keys, wrong field counts, nonfinite entries and absolute discrepancies above 1e-10. It compares 3,780 values with 60-digit reference calculations. The largest observed discrepancy was 1.089e-13 in the tube example. Differentiating the radius and acceleration at the seam uses second derivatives to avoid division by zero. Compactness, common time bounds, the physical tube signature and the two spinor matrix norms are checked independently.

A further consistency check solves the implicit phase equation and differentiates both metric coefficients directly at all combinations of blue fraction 0.12, 0.59 and 0.96 and time −2.7, 0, 1.6 and 2.7. It checks the time-time, time-radial, radial and angular Einstein equations and the radial derivative identity. Residuals are below 1e-48 in these units. This finite check complements the analytic reasoning. It cannot establish a global theorem.

### Regenerate the tables

On Windows, use the [build driver](../../tools/mach/run.py) with Ubuntu-24.04 under WSL2, the [CMake script](../../tools/mach/build-c.sh) and the listed runtimes. Each example README also gives commands for that example alone.

```powershell
python tools/mach/run.py python rust c wolfram maple matlab
python tools/mach/run.py worksheet
```

Run the generated input group in the opened Maple desktop worksheet. It reads the five distinct Maple files and writes five further outputs into build/mach. Then collect the results. Collection compares the fresh desktop and batch outputs and validates every implementation before replacing any published tables.

```powershell
python tools/mach/check.py --collect
```

### Regenerate both books

```sh
python tools/mach/publish.py --pdf --figures
python tools/mach/package.py
python tools/mach/package.py --verify
```

The [publication script](../../tools/mach/publish.py) uses the shared [Markdown renderer](../../tools/edition.py). Every numbered folder has a Python drawing script, a TikZ drawing and a standalone drawing wrapper. Figure 4 locates the open endpoint by bisection and shows the excluded branch dashed. PNGs illustrate the Markdown. Each generated LaTeX file contains the full vector drawings. Each can be compiled on its own with pdfLaTeX, Latin Modern, AMS packages, TikZ and hyperref.

The [packager](../../tools/mach/package.py) checks local links, embedded PDF targets against reference definitions and expected page counts. It records SHA-256 hashes after normalizing text to LF. PDF and PNG hashes use exact bytes. The manifest omits its own hash and the enclosing ZIP. PDF timestamps can change upon recompilation. The edited Markdown, generated sources, figures, example programs, CSVs and verification tools are included. Local scratch files, build caches, absolute-path Maple worksheets and external publications are excluded.
