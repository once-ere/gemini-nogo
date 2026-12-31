# Five experiments with tagged dust

[Graduate PDF](../output/pdf/mach-technical.pdf) · [Technical derivation](../docs/mach/mach-technical.md) · [Standalone TeX](../docs/mach/mach-technical.tex) · [Results of the six-language comparison](mach-comparison.txt)

[High school PDF](../output/pdf/mach-guide.pdf) · [Student guide](../docs/mach/mach-guide.md) · [Standalone TeX](../docs/mach/mach-guide.tex)

[Provenance and complete build instructions](../docs/mach/PROVENANCE.md) · [Manifest](../docs/mach/manifest.json)

Every numbered folder is independent. Each contains exactly six language directories inside its own `code/`, plus a sibling `results/` and `figures/`. The same physical model supplies the inputs. We measure lengths and times in the recovered central length unit, set the profile parameter to 2 and set the speed of light to 1.

| Example | Read or run | Test |
|---|---|---|
| 06 | [Count the dust](06-matter/) | Recover the initial radius and radial scale from composition and rest mass. |
| 07 | [Compare three tidal directions](07-attraction/) | Locate the change from radial compression to stretching. |
| 08 | [Send two light fronts](08-trapped-spheres/) | Find when the outward area first stops increasing on a given shell. |
| 09 | [Trace the family of marginal spheres](09-trapping-tube/) | Identify the physical part of the curve and check its spacelike signature. |
| 10 | [Switch a Wilson term on and off](10-wilson-graph/) | Measure violation of the ordinary chiral anticommutator on geodesic edges. |

## Verify the archived numbers

With Python 3.10 or newer, run these commands at the repository root.

```sh
python -m pip install -r tools/mach/requirements.txt
python tools/mach/check.py
```

The verifier reconstructs all 630 values per language with 60 decimal digits and checks the row identifiers and dimensions. It also differentiates the metric and checks the Einstein equations at 12 points across the expanding and contracting phases, including the instant of rest. The figures come from each example's recorded Python output. The counts and rates are model predictions. Their numerical agreement tests the implementations and leaves the postulates open to criticism.
