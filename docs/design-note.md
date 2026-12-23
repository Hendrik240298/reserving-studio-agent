# An AI agent for actuarial reserving

*Public design note for Reserving Studio Agent*

The hard part of reserve review is often what happens around the fit: deciding which movements to look at, rerunning assumptions, comparing results, and leaving enough evidence that someone can reproduce the review next quarter. Reserving Studio Agent puts those steps in a workflow an actuary can run, inspect and repeat.

## Keep the engine in charge of the numbers

The Python engine builds triangles and fits the reserving scenarios on top of `chainladder-python`. The assistant chooses a documented tool, passes explicit inputs, then reads the result to answer the question. You can run the exact same command without a model. If the tool fails, the assistant has no calculation to report.

A development-drop review illustrates why this distinction matters. An outlier rule can flag an age-to-age factor, and a refit can quantify the sensitivity to excluding it. Neither tells you whether a large claim, a data correction, or a genuine change in development caused the observation. That takes more evidence and actuarial judgment. A scenario packet records what was tested; it does not authorize a new analysis basis or book a reserve.

## Bring the workflow to the workspace

The project ships Python commands, tool contracts, and review playbooks. An AI coding workspace can use them to run an analysis and explain its outputs. The workspace supplies chat, model access and command approvals; the repository does not need its own chat application. The same commands are useful in a plain terminal.

## What the public repo demonstrates

You can run a drop review on the bundled quarterly example, compare fitted development factors across explicit scenarios, render triangles as Markdown, and assemble existing evidence into a final report. The [example packet](example-drop-review.md) comes from an actual drop-review run. Enterprise connectors and live claim-level investigations are not part of this public demo.

This checkout uses the installed `reserving-studio-core` wheel and explicitly selects its Agent calculation policy. Core also ships the separate Studio policy; it is not substituted for Agent's. The quarterly regression fixture checks raw results and fitted factors before and after the same candidate exclusions.
