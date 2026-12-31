# Reading a quantum tide

Can a gravitational field carry a signal from a quantum source to a detector and end the experiment unchanged? A single vibration can. A continuous band requires a different protocol. The seven calculations below follow the signal, the energy and the record.

| Edition | Compiled PDF | Markdown | Standalone LaTeX |
|---|---|---|---|
| Graduate | [Reading a quantum tide](../output/pdf/tidal-technical.pdf) | [22 sections](../docs/tidal/tidal-technical.md) | [TeX](../docs/tidal/tidal-technical.tex) |
| High school | [Can gravity carry a message?](../output/pdf/tidal-guide.pdf) | [14 sections](../docs/tidal/tidal-guide.md) | [TeX](../docs/tidal/tidal-guide.tex) |

| Experiment | What to check | Rows per language |
|---|---|---|
| [17. A tidal oscillator writes a signal](17-mode/) | Track the information left behind when one radiative mode completes a cycle. | 33 |
| [18. Reading and disturbing a source](18-instrument/) | Compare information gained, interference lost and the chance of undoing a record. | 33 |
| [19. Coherence can return](19-memory/) | Test a memoryless loss rule against an explicit spectrum of weak gravitational waves. | 41 |
| [20. A noncommuting matter interaction](20-exchange/) | Follow transitions from an excited source and track the interaction energy. | 25 |
| [21. How separation spoils a shared phase](21-distance/) | Determine when two quadrupoles can be treated as sharing the same tide. | 33 |
| [22. Short-distance sensitivity](22-cutoff/) | Compare short-distance sensitivity of the response and of the lost contrast. | 33 |
| [23. An increasingly accurate continuum detector](23-pulse/) | Tune a smooth pulse to read a source through an entire band of modes. | 31 |

![Error probability and energy carried away as the duration grows](../docs/tidal/figures/pulse.png)

**Reading the graph.** Each labeled vertical step is a factor of 100. At pulse width 8, the chance of a wrong answer is about 0.0061 percent. This assumes coincident responses, a calibrated phase and a noiseless apparatus apart from the quantum field. The energy curve uses the form-factor frequency as its energy unit.

## Run and verify

Each folder contains exactly six directories in `code/`. They are `python`, `c`, `rust`, `wolfram`, `maple` and `matlab`. See the README in that example for standalone commands. The C projects use CMake and Clang on Ubuntu in WSL2. The Rust projects each have their own Cargo package. Each example's plotting program in `code/python/` creates its own TikZ drawing and LaTeX wrapper in `figures/` from the local Python table in `results/`.

To check all archived numerical results from the repository root or extracted archive, use Python 3.10 or newer and run

```sh
python -m pip install -r tools/tidal/requirements.txt
python tools/tidal/check.py
```

[Build instructions and provenance](../docs/tidal/PROVENANCE.md) · [Comparison record](tidal-comparison.txt) · [File manifest](../docs/tidal/manifest.json)

The seven programs per environment test the stated weak-field models. They cannot establish a theory of strong gravitational fields, a universal high-frequency limit or the physical existence of the proposed record-selection events.
