# Reserving Studio Agent: An AI agent for actuarial reserving

**The vision is to help actuaries make reserving decisions with a clearer view of which assumptions matter and what they imply.**

AI helps actuaries explore those implications by running scenarios with reproducible actuarial tools and bringing the results together for comparison.

Routine work should already be done when the actuary needs it. AI and automation should prepare the evidence, run the established checks, and bring the results directly to the actuary. **The actuary decides where to dig deeper. The agent brings them the evidence and analysis to do it.**

That means spending less of the close assembling files, rerunning standard comparisons, or recovering last quarter's reasoning. It also makes room for questions that were worth asking all along but took too much work to pursue. The actuary sets the direction and makes the call.

## What that could look like during a close

The actuary starts with the movements that matter: *Which segments developed differently from what we expected?* A follow-up should be as straightforward as asking whether the movement is concentrated in a few claims or spread across the book. With the right data, the agent should be able to bring back the evidence, run an alternative scenario, and show whether the result is material to the estimate. Where the data can't distinguish between explanations, the answer should say so.

The reserving engine calculates the results. The agent runs the tools and brings back work the actuary can inspect and reproduce. A comparison can be ready before it is requested, but the actuary still decides what it means and whether to change the selected basis.

## What works today

The public repository contains the reserving tools and review workflows. You can run them directly in Python or use them from an AI workspace that can run local commands.

| If you want to… | The tools can… |
| --- | --- |
| Investigate unusual development factors | Flag age-to-age ratios for review and show how excluding the flagged factors together changes projected ultimates. |
| Test different fitting assumptions | Compare loss development factors across scenarios with explicit averaging, exclusion, and tail settings. |
| Inspect the input or hand off a review | Render incurred, premium, and age-to-age triangles as Markdown and combine existing tool outputs into a review report. |

[Read the worked example](docs/example-drop-review.md) to see what the tools return. Automatic preparation ahead of the close and the full quarter-on-quarter investigation described above are part of the vision, not features of this checkout. See the [design note](docs/design-note.md) for how the agent and engine fit together.

## Try it on the quarterly example

From the repository root, create a virtual environment with `python -m venv .venv` and activate it using your platform's activation command. The example was verified with Python 3.14.

`requirements.txt` installs the `reserving-studio-core` 0.1.0 wheel from the [Core release](https://github.com/Hendrik240298/reserving-studio/releases/tag/core-v0.1.0). No Studio checkout or model account is needed.

```sh
python -m pip install -r requirements.txt
python -m harness.cli drop-review --config examples/config_quarterly.yml --candidate-limit 5
```

The command writes a Markdown review packet and prints its path. No model account is required. The candidate limit is not a hard cap: the tool retains high-priority flags. The reported change in ultimates is for the combined exclusion scenario, not the effect of any one flag.

To try it in chat, open the checkout in an AI workspace, ask it to read [`AGENTS.md`](AGENTS.md), then ask:

> Run the quarterly drop review on the bundled example. Which factors stand out, and how much do projected ultimates change if we exclude the flagged factors together?

The workspace supplies the chat interface; this repository supplies the reserving tools. Run `python -m harness.cli --help` for the available commands, or see the [tool inventory](harness/tools/README.md) for inputs and outputs.

## Development

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Read [TELOS.md](TELOS.md) for the project's operating principles. Keep private data, credentials, and generated reports out of Git.
