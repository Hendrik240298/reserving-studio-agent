# Harness Native Reserving Studio

This directory contains the markdown-facing scaffold for the Harness Native Reserving Studio prototype.

The harness is only an orchestration shell. The installed `reserving-studio-core` wheel provides input loading and the deterministic `AgentReserving` and `AgentTriangle` classes. Follow the [installation instructions](../README.md#try-it-on-the-quarterly-example) before running these commands.

## Supported V1 Workflow

- Native drop analysis on the quarterly example config using the deterministic `Triangle` / `Reserving` backbone.
- LDF comparison across explicit reserving scenario settings against the implicit default baseline.
- Triangle to markdown for cumulative or incremental value triangles, plus cumulative A2A rendering.
- Final report composition for storing one final markdown per conversation from existing tool result files plus optional AI-authored scaffolding.

Run:

```bash
uv run python -m harness.cli drop-review \
  --config examples/config_quarterly.yml \
  --candidate-limit 5
```

The command writes a markdown review packet under `harness/artifacts/` unless `--output` is provided.

## Read Next

- `harness/tools/README.md`
- `harness/tools/drop_review.md`
- `harness/tools/ldf_compare.md`
- `harness/tools/triangle_to_markdown.md`
- `harness/tools/final_report.md`
- `harness/skills/README.md`
- `harness/skills/drop-review/SKILL.md`
- `harness/skills/triangle-to-markdown/SKILL.md`
- `harness/workflows/drop_review.md`
- `harness/templates/drop_review_packet.md`
- `harness/templates/final_report.md`

Use `harness/tools/README.md` as the deterministic tool inventory before deciding which tool or skill to use.

## Rules

- Use deterministic CLI capabilities only.
- Do not invent reserving calculations.
- New harness tools should use the installed Core API, not Studio GUI or control-plane modules.
- Do not create or modify skills automatically; only do that when the user explicitly asks.
- Do not treat the markdown packet as human acceptance or booking approval.
- If the deterministic command fails, report the failure instead of filling in missing results.
