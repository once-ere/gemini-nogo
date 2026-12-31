# Six experiments with quantum coherence and gravity

Start with a single particle. End with a universe whose expansion depends on quantum radiation. Each folder has independent programs, results, drawing code and a run guide.

| Edition | Compiled book | Markdown | Standalone LaTeX |
|---|---|---|---|
| Graduate | [Can coherence gravitate?](../output/pdf/clock-technical.pdf) | [18 sections](../docs/clock/clock-technical.md) | [TeX](../docs/clock/clock-technical.tex) |
| High school | [A clock that slows with space](../output/pdf/clock-guide.pdf) | [12 sections](../docs/clock/clock-guide.md) | [TeX](../docs/clock/clock-guide.tex) |

| Experiment | What to check | Cases per language |
|---|---|---|
| [11. One fermion and a phase scan](11-particle/) | Predict a detector fringe as the scalar clock advances. | 41 |
| [12. Two occupied modes and a protected coherence](12-pairs/) | Use two fermions to distinguish collective dephasing from independent disturbances. | 33 |
| [13. A control that violates energy conservation](13-energy/) | Check a deliberately incompatible change to the free Hamiltonian. | 25 |
| [14. A quantum source for the expansion](14-radiation/) | Build the radiation source and a phase-sensitive observable from the same field. | 49 |
| [15. Einstein evolution with the trace anomaly](15-expansion/) | Solve for the Hubble rate including the trace anomaly of two massless Dirac fields. | 33 |
| [16. Residual visibility at late times](16-visibility/) | Test how much normalized interference survives in an expanding spacetime. | 33 |

## Reproduce the results

Each example contains its own `code/python/`, `code/c/`, `code/rust/`, `code/wolfram/`, `code/maple/` and `code/matlab/`. The drawing generator lives in `code/python/` inside the same example. The adjacent `figures/` and `results/` hold generated vector art and six independent numerical tables.

From the repository root or extracted ZIP, with Python 3.10 or later, run

```sh
python -m pip install -r tools/clock/requirements.txt
python tools/clock/check.py
```

[Full build instructions and source record](../docs/clock/PROVENANCE.md) · [Comparison report](clock-comparison.txt) · [Manifest](../docs/clock/manifest.json)

The runs test numerical predictions and internal consistency. The physical clock, the common phase law and the semiclassical approximation are assumptions. The mixing case deliberately shows where one would need to modify the equations again.
