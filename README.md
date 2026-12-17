# journal-capes-finder

Dual-platform repository hosting the **journal-capes-finder** skill for both **Claude** and **Gemini**, including deterministic lookup scripts, CAPES agreement journal lists, scoring rubrics, report templates, and identical benchmark suites for cross-model evaluation.

## Repository Structure

```
.
├── claude/
│   └── journal-capes-finder/   # Claude Code & Claude.ai skill + benchmark
├── gemini/
│   └── journal-capes-finder/   # Gemini CLI & Gemini app skill + benchmark
├── LICENSE
└── README.md
```

Both `claude/journal-capes-finder/` and `gemini/journal-capes-finder/` share the exact same:

- **CAPES reference lists** (`references/data/*.md`: Elsevier, Springer Nature, Wiley, ACM)
- **Lookup helper** (`scripts/capes_lookup.py`, Python 3.8+ standard library only)
- **Scoring rubric & report template** (`references/scoring-rubric.md`, `references/report-template.md`)
- **Benchmark datasets** (`benchmark/cases.csv` with 32 core + 4 truncated stress cases, and `benchmark/cases_random.csv` with 32 random cases)

Each folder adapts `SKILL.md`, `README.md`, and the benchmark evaluation instructions to its respective platform.

## Quick Start

- **Claude:** see [`claude/journal-capes-finder/README.md`](claude/journal-capes-finder/README.md)
- **Gemini:** see [`gemini/journal-capes-finder/README.md`](gemini/journal-capes-finder/README.md)

## Running the Automatic Benchmark

From either platform folder:

```bash
python3 benchmark/run_coverage.py --strict
python3 benchmark/run_coverage.py --cases benchmark/cases_random.csv --out benchmark/coverage_random.md --strict
```

## License

MIT License. See [`LICENSE`](LICENSE).
