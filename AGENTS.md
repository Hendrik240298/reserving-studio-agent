# Working on Reserving Studio Agent

Read [TELOS.md](TELOS.md), the [harness guide](harness/README.md), and the relevant contract in the [tool inventory](harness/tools/README.md) before changing a workflow.

- `harness/` owns CLI tools, review workflows, templates and evidence formatting. `source/` holds the deterministic reserving engine used by this checkout. Keep calculations out of the workflow and reporting layers.
- Do not silently change reserving assumptions or mistake a generated report for approval. Do not invent results when a tool fails.
- Use the supplied fixtures or new synthetic data for tests. Keep live data, credentials and generated artifacts out of Git. Use only approved systems for any sensitive data.
- Do not modify or promote a skill unless requested.
- Run the unit suite and the relevant CLI workflow before claiming a change works.
