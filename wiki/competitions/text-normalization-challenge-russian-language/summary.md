# Text Normalization Challenge - Russian Language (2017)

**Modality:** text · **Task:** classification · **Metric:** accuracy · **Domain:** nlp_text_normalization · **Prize:** $25,000 · **Teams:** 162

The competition required Russian text normalization, classifying and correcting linguistic errors in raw text. Winning solutions utilized a diverse mix of fully convolutional sequence-to-sequence models, memory-augmented neural networks, and sophisticated rule-based pipelines. The most critical insight is the balance between complex, data-intensive deep learning models and the efficiency gained from carefully engineered, interpretable linguistic rules.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [accuracy](../../by_metric/accuracy.md) · [nlp_text_normalization](../../by_domain/nlp_text_normalization.md) · [2017](../../by_year/2017.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)

This competition centered on Russian text normalization, with top solutions spanning a spectrum from deep learning architectures to rule-based pipelines. Winning approaches ranged from fully convolutional sequence-to-sequence models and memory-augmented neural networks to hybrid XGBoost classifiers and extensive linguistic rule engineering, highlighting the trade-offs between data-driven learning and manual feature design under compute constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_04_jtoffler-baseline-improvement-lb-9750-to-9751](notebooks/votes_04_jtoffler-baseline-improvement-lb-9750-to-9751/baseline-improvement-lb-9750-to-9751.ipynb)
- [votes_05_kambarakun-what-shoud-we-do-in-russian-challenge](notebooks/votes_05_kambarakun-what-shoud-we-do-in-russian-challenge/what-shoud-we-do-in-russian-challenge.ipynb)
- [votes_07_danavg-explore-russian-text-normilization-challenge](notebooks/votes_07_danavg-explore-russian-text-normilization-challenge/explore-russian-text-normilization-challenge.ipynb)
- [votes_08_innakt-russianclassificationchallenge](notebooks/votes_08_innakt-russianclassificationchallenge/russianclassificationchallenge.ipynb)
- [votes_10_leogan-explore-and-analyse-data](notebooks/votes_10_leogan-explore-and-analyse-data/explore-and-analyse-data.ipynb)

The top-voted notebooks primarily establish fast, interpretable baselines for a Russian text normalization task, heavily relying on frequency-based lookup tables, manual CSV parsing, and case-restoration heuristics. Exploratory analyses systematically quantify label distributions, mismatch rates, and structural patterns to inform downstream modeling. A minority of contributions introduce lightweight rule-ML hybrids, such as Naive Bayes classifiers with hand-crafted linguistic features, while complex architectures and advanced ensembling remain absent.
