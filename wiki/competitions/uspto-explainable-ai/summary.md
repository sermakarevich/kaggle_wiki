# USPTO - Explainable AI for Patent Professionals (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** patent_analysis · **Prize:** $50,000 · **Teams:** 571

This patent retrieval competition required optimizing boolean search queries under strict token limits, making traditional machine learning models unsuitable. Winning solutions focused entirely on rule-based query construction, utilizing advanced optimization techniques like simulated annealing and integer linear programming. The most critical insight was that success depended on discovering undocumented query syntax and aggressively pruning high-frequency noise to maximize precision and recall.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [patent_analysis](../../by_domain/patent_analysis.md) · [2024](../../by_year/2024.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_13](solutions/rank_13/solution.md)

This patent retrieval competition centered on optimizing boolean search queries under strict token limits rather than training traditional machine learning models. Winning approaches universally pivoted toward rule-based query construction, leveraging custom indexing, frequency filtering, and advanced optimization techniques like simulated annealing, beam search, and integer linear programming. Success hinged on discovering undocumented query syntax, aligning validation distributions with the test set, and aggressively pruning high-frequency noise to maximize precision and recall.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_andrey67-uspto-annealing-lb-0-31](notebooks/votes_01_andrey67-uspto-annealing-lb-0-31/uspto-annealing-lb-0-31.ipynb)
- [votes_02_aerdem4-uspto-llm-solution-prompt-eng](notebooks/votes_02_aerdem4-uspto-llm-solution-prompt-eng/uspto-llm-solution-prompt-eng.ipynb)
- [votes_03_tubotubo-uspto-simulated-annealing-baseline](notebooks/votes_03_tubotubo-uspto-simulated-annealing-baseline/uspto-simulated-annealing-baseline.ipynb)
- [votes_04_awsaf49-uspto-kerasnlp-starter](notebooks/votes_04_awsaf49-uspto-kerasnlp-starter/uspto-kerasnlp-starter.ipynb)
- [votes_05_sohier-basic-whoosh-search-demo](notebooks/votes_05_sohier-basic-whoosh-search-demo/basic-whoosh-search-demo.ipynb)
- [votes_06_simonagradinaru-uspto-simple-query-15-cpc-codes](notebooks/votes_06_simonagradinaru-uspto-simple-query-15-cpc-codes/uspto-simple-query-15-cpc-codes.ipynb)
- [votes_07_mbmmurad-understanding-the-competition](notebooks/votes_07_mbmmurad-understanding-the-competition/understanding-the-competition.ipynb)
- [votes_08_seshurajup-lb-0-11-uspto-single-cpc-query](notebooks/votes_08_seshurajup-lb-0-11-uspto-single-cpc-query/lb-0-11-uspto-single-cpc-query.ipynb)
- [votes_09_satyaprakashshukl-ai-for-patent-professionals-eda](notebooks/votes_09_satyaprakashshukl-ai-for-patent-professionals-eda/ai-for-patent-professionals-eda.ipynb)
- [votes_10_tanakar-sa-cpc-title-abst-clm-desc-10-5-allpub-cupy-sub](notebooks/votes_10_tanakar-sa-cpc-title-abst-clm-desc-10-5-allpub-cupy-sub/sa-cpc-title-abst-clm-desc-10-5-allpub-cupy-sub.ipynb)

The community's top notebooks primarily focus on heuristic baselines, LLM-driven prompt engineering, and utility tutorials rather than traditional machine learning architectures. Contributors demonstrate how to optimize boolean search queries using simulated annealing, frequency-based CPC aggregation, and GPU-accelerated set intersections. Several notebooks also provide essential exploratory data analysis and detailed guides on navigating the Whoosh search index and competition evaluation metrics.
