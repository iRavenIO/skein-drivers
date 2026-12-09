# Decisions

Decisions made while building. One row per decision.

| Question | Decision | Task |
|---|---|---|
| How do the repositories name each other? | The workspace folder holds `Core/`, `Drivers/` and `Steps/`. Sibling paths, `[tool.uv.sources]` and the CI checkout folders use `../Core`, `../Drivers`, `../Steps`. The GitHub names (`iRavenIO/Skein`, `iRavenIO/skein-drivers`, `iRavenIO/skein-steps`) do not change. | workspace |
| Which core does this repository build on? | The core's version 0.2.1 (its Stage 13): the language of its docs/20, rules and the result cache on steps, and `skein.rows`. Every package depends on `skein>=0.2.1,<1`. | plan 0.2.1 |
| What do `files.index` and `files.slice` add, now that the core indexes list files for outlines? | What the core's reader does not do: JSON arrays inside a document (`at`), JSON too large to load (streamed with `ijson`), and slices of many rows for one step. Both use the core's offsets format, so a `Rows` from either is read by either; a test proves it. | plan 0.2.1 |
| Why a `search` driver, and why BM25? | Grounding a model's answer in documents needs passages, and passages need a search. BM25 needs no model and no dependency, gives the same result every time, and fits corpora of a few hundred megabytes. Embeddings need a model, and a driver never calls another driver, so they will be a class of their own with its own provider client. | plan 0.2.1 |
