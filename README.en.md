# AI-Native Game Development Pipeline

[中文版 README](README.md) · [Case study](docs/case-study-asmr3drunner.md) · [Roadmap](docs/roadmap.md)

A standard operating procedure for building games with AI agents and MCP
(Model Context Protocol) tooling, written for solo developers and small
teams. It covers the full loop: concept and core-loop design, greybox
prototyping, MCP-driven 3D and engine pipelines, automated QA, and
compliant release.

## Why this exists

AI tools make it easy to generate code and assets quickly, and just as
easy to accumulate an unmaintainable project in three days. This
repository collects the guardrails that keep AI-assisted development
shippable: spec-driven structure, data-driven configuration, greybox
validation before asset production, standardized asset cleanup, and
quality gates at every stage.

## The pipeline

| Stage | Focus | Key deliverable |
| --- | --- | --- |
| 0 | Toolchain and MCP setup | Agent + DCC + engine loop, `AGENTS.md` charter |
| 1 | Concept, core loop, numeric design | One-pager, simulation-checked balance tables |
| 2 | Greybox and 3C prototyping | Playable whitebox level |
| 3 | AI art and 3D asset pipeline | Cleaned, engine-ready assets (retopo, UV, colliders) |
| 4 | Spec-driven architecture | Data-driven, event-based, modular code |
| 5 | Audio, voice, localization | Stem-based BGM, normalized SFX, string tables |
| 6 | Automated QA and polish | Config validation, auto-playtest bots, perf budgets |
| 7 | Release and live ops | AI-content disclosure, store page, feedback clustering |

## Real project, not just theory

The workflow was applied end to end on **ASMR3DRunner**, a 3D ASMR
runner prototype co-developed by a human designer and AI agents: the
human owned design decisions, bug diagnosis, and acceptance; AI
generated and revised code and assets under direction, with a review
gate at each stage. Two themed levels are playable today (a third is at
paper-design stage), the first level went through 17 iterations, and
the shipped web build is public:

- Play it (landscape): https://asmr3drunner-r7.ttong0049.workers.dev/
- Full write-up: [docs/case-study-asmr3drunner.md](docs/case-study-asmr3drunner.md) (Chinese)

## Runnable examples

Everything in `examples/` is standard-library Python with tests:

```bash
python examples/validate_game_config.py examples/sample_config.json
python examples/monte_carlo_balance.py --runs 10000 --seed 42
python -m unittest discover -s tests -v
```

- `validate_game_config.py` — catches duplicate IDs, broken
  cross-references, and negative values in data-driven game configs.
- `monte_carlo_balance.py` — simulates thousands of fights to surface
  balance problems before playtests do.

## Templates

- `templates/AGENTS.md` — agent charter for your game repo (architecture
  rules, naming standards, MCP safety boundaries)
- `templates/GDD_TEMPLATE.md` — lightweight, AI-collaboration-friendly
  game design document
- `checklists/RELEASE_CHECKLIST.md` — quality gates from greybox to
  release compliance

## Contributing

Issues and pull requests are welcome — especially workflow reports from
real projects. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. Use it in personal and commercial game projects.
