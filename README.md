# Reserving Studio Agent

A harness for reproducible actuarial reserving reviews. Deterministic Python tools calculate the evidence; the agent helps choose tools and explain the outputs. A report is not approval to change a reserving basis or book reserves.

## Quickstart

From the repository root, create a virtual environment with `python -m venv .venv` and activate it using your platform's activation command. The baseline was verified with Python 3.14.

```sh
python -m pip install -r requirements.txt
python -m harness.cli drop-review --config examples/config_quarterly.yml --candidate-limit 5
```

The quarterly example writes a Markdown packet with flagged link ratios and the impact on ultimates of dropping those factors together. No model account is required. High-priority flags are retained even if they exceed `--candidate-limit`.

Run `python -m harness.cli --help` to find LDF comparison, triangle-to-Markdown and final-report commands. See the [tool inventory](harness/tools/README.md) for inputs and output contracts, and [TELOS.md](TELOS.md) for operating principles.

## Tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Keep private data and generated reports out of Git. This project does not ship a GUI or run a legacy chat server.
