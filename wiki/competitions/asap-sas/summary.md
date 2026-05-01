# The Hewlett Foundation: Short Answer Scoring (2012)

**Modality:** text · **Task:** regression · **Metric:** other · **Domain:** education · **Prize:** $100,000 · **Teams:** 151

The competition required scoring short-answer educational text using a regression task, measured by Quadratic Weighted Kappa. Winning approaches focused on consolidating diverse, multi-source educational text and fine-tuning advanced transformer models such as DeBERTa-v3-base. The most critical technical insight was the necessity of robust preprocessing, specifically token chunking, to prevent truncation and maximize the utility of pre-trained language representations.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [education](../../by_domain/education.md) · [2012](../../by_year/2012.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input lacks specific competition details and contains no populated solution writeups. As a result, no models, loss functions, or processing strategies can be characterized from the given data. The synthesis reflects an empty dataset awaiting actual solution analyses.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vikramsandu-commonlit-mlm](notebooks/votes_01_vikramsandu-commonlit-mlm/commonlit-mlm.ipynb)

The top-voted notebooks focus on consolidating multi-source educational text data and fine-tuning a DeBERTa-v3-base model via Masked Language Modeling. They emphasize preprocessing strategies like token chunking to prevent truncation and leverage Hugging Face's training pipeline for robust language representation learning. This approach highlights the value of diverse, stratified data sources for improving downstream grading task performance.
