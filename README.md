![Kaggle](kaggle-logo.png)

# kaggle_wiki

A structured knowledge base of Kaggle competitions — solutions, notebooks, and indexes — built for fast lookup and reuse.

## Structure

```
wiki/
  competitions/<slug>/
    summary.md          # overview, tags, solution & notebook summaries
    meta.json           # structured metadata
    solutions.json      # aggregated solutions data
    notebooks.json      # aggregated notebooks data
    solutions/<rank>/   # solution.md + analysis.json per ranked solution
    notebooks/<name>/   # *.ipynb + analysis.json per top notebook
  by_modality/          # index by data modality
  by_task/              # index by task type
  by_metric/            # index by evaluation metric
  by_domain/            # index by domain
  by_year/              # index by competition year
  by_model_family/      # index by model family
  by_framework_family/  # index by ML framework
  by_notebook_purpose/  # index by notebook purpose
  by_ensembling/        # index by ensembling technique
  index.md              # root index
```

## Usage

```bash
just ingest <slug>      # ingest a single competition
just ingest-all         # ingest all (with Ollama AI summaries)
just ingest-all-fast    # ingest all (no AI summaries, fast)
just rebuild-indexes    # rebuild index pages from existing data
```

Source data: [`aikaggler`](../aikaggler).
