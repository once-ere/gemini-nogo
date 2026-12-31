# Source record for the projective-space model

**31 December 2026** · [Graduate text](echo-technical.md) · [Student text](echo-guide.md) · [Program index](../../examples/README.md) · [Verification](../../examples/comparison.txt)

## Origin and decisions

The request asked for a spacetime with three spacelike and one timelike direction, a Dirac-like quantum field, Mach's principle and an assessment of no-go proofs. OpenAI Codex prepared this proposal, derivations, software, figures and two expositions. It has not undergone independent peer review. This record makes no claim of first discovery or empirical confirmation.

The immediate predecessor is the [preserved audit at 3cbdf93](https://github.com/once-ere/gemini-nogo/tree/3cbdf93c36b78ffdbd1dfdf84602face7bddf445). Its [source history](https://github.com/once-ere/gemini-nogo/blob/3cbdf93c36b78ffdbd1dfdf84602face7bddf445/PROVENANCE.md) distinguishes a reported live Google AI Mode answer from two saved renderings of another answer. Neither response is evidence for the mathematical correctness of this new model. The new equations are specified independently.

| Ingredient | Origin and status | Graduate pages |
|---|---|---|
| Three-dimensional round projective sections, open time and vanishing cosmological constant | Chosen model class. The underlying manifold and its spin structures are known. The causal-curve proof uses the conformal cylinder. | 2 |
| Separately conserved dust and radiation | Standard Friedmann equations. The parametric solution is derived from the oscillator and the constraint. See [Faraoni, Jose and Dussault](https://arxiv.org/abs/2107.12488). | 3, 5 |
| Meaning of Mach's principle | Chosen test of uniqueness and of the empty limit within a fixed sector. Compare [Bičák, Katz and Lynden-Bell](https://arxiv.org/abs/0803.4106) and [Schmid](https://arxiv.org/abs/0806.2085). The homogeneous calculation has no rotating perturbations. | 4 |
| Null return and recovery of the two parameters | Derived from the shortest noncontractible geodesic and the two-fluid solution. The delay and derivative refer to comoving proper time. | 5–6 |
| Mass proportional to the fourth root of radiation density | Phenomenological choice. Exact conformal reduction follows from [Gérard and Stoskopf](https://arxiv.org/abs/2108.11955), sections 2.2, 2.3.7 and 2.4. The state is transported from the static cylinder. | 6–7 |
| Spin spectrum | Independent angular momentum calculation in the stated left frame. Compare the general lens-space formulas of [Boldt and Lauret](https://arxiv.org/abs/1412.2599). | 8, 13 |
| Massless exchange and massive transfer | Consequences of the signed spectrum and the specified block Hamiltonian. No detector probability or creation rate is inferred from a block weight. | 9 |
| Five theorem tests | The named formulations and the exact citations T1–T7 appear on p. 15. E5 is a diagnostic calculation on a separate flat Euclidean momentum torus. | 10–12 |
| Finite-dimensional obstruction | Direct proof using commuting number projections and the CAR. It requires arbitrarily many orthogonal modes. | 12 |

The universal version of the request is untenable. A continuum spinor with the stated CAR obeys a no-go statement proved in this model. Relaxing the Poincaré scattering hypotheses cannot answer a lattice question. Strong determination of topology, spin signs and the full gravitational initial data by matter has not been established. The classical sector predicts the geometry only after homogeneity, isotropy, topology and the field equations are fixed.

## Numerical chain of custody

The new edition consists of **five independent example directories**. Each contains one Python program, one CMake project in C, one Cargo crate, one WolframScript file, one Maple source file and one MATLAB function. They compute their own values. No program reads another language's answers. The local plotting scripts use the verified Python records. All plotted points are mathematical samples. The first figure is a schematic, with no fitted parameters.

| Stage | Recorded local environment | Verification |
|---|---|---|
| Python | CPython 3.14.5 on Windows | Standard library calculations. The verifier uses mpmath 1.3.0. |
| Rust | Cargo 1.100.1 on Windows | Five offline release builds, one passing Cargo test per crate. No third-party crates. |
| C | Ubuntu 24.04.5 LTS under WSL2, Linux 6.6.87.2, CMake 3.28.3, Ubuntu Clang 20.1.2 | Five C17 builds with warnings treated as errors. CTest executed each binary. All output rows were then checked independently. |
| Wolfram Language | WolframScript with Windows kernel 15.0.1 | Exact expressions followed by numerical CSV output. E1 simplifies the constraint symbolically. E4 uses MatrixExp. |
| Maple | Maple 2025.1, build 1932578 | The requested maplew.exe worksheet executed each separate file. Each table was byte-identical to a second run with cmaple.exe before newline normalization. |
| MATLAB | R2025b, 25.2.0.2998904 | Five individual functions evaluated in batch. E2 uses numerical quadrature. E4 uses expm and checks unitarity. |
| Publication | MiKTeX 26.5, pdfTeX 1.40.29, Poppler 26.11.0 | Embedded TikZ in the LaTeX, PNG in Markdown, two passes for each guide and separate builds of the five drawing files. |

The WSL environment had CMake, standard system headers, the LLVM 20 runtime and no upstream clang on its search path. The local build used Ubuntu package downloads extracted under the ignored build directory. No global compiler was replaced. A normal Clang installation on the Ubuntu search path also works. These were the project-local setup commands in Ubuntu from the repository root.

```sh
mkdir -p build/llvm
cd build/llvm
apt-get download clang-20 libclang-cpp20 libclang-common-20-dev
for archive in *.deb; do dpkg-deb -x "$archive" runtime; done
```

## What was actually checked?

The [independent reference calculation](../../tools/projective/check.py) uses 60 decimal digits of working precision and rejects missing or extra cases, incorrect keys, non-finite numbers and absolute errors greater than 0.0000000001. It solves for the endpoint, integrates proper time, differentiates the redshift numerically, recovers both matter parameters, counts angular momentum branches, exponentiates the Hamiltonian and evaluates the corner Jacobians. The test checks signs and phases as well as squared weights.

The tests cover 65 + 31 + 16 + 32 + 16 = 160 cases per language. There are 960 data rows and 4,800 numerical fields after the two integer keys. The largest observed absolute deviation was approximately 2.376 × 10⁻¹⁴ in E2. E1 includes two formal limiting rows. No field theory is defined at those singular endpoints. Near-zero values may differ in their last digits across machines.

The implementation checks cannot prove the infinite-mode claims, certify observational viability or demonstrate quantum backreaction. The figures and the two expositions share a single analysis. Agreement among implementations tests the encoded mathematics and cannot justify the model assumptions.

The [archive manifest](manifest.json) records source and output fingerprints. Text is normalized to LF before hashing. The manifest and the enclosing ZIP are excluded from their own file list. Recompiling may change PDF metadata. The original two AI-response PDFs, private notes, language build caches and absolute-path worksheet are excluded. The generated worksheet is reproducible with the driver.
