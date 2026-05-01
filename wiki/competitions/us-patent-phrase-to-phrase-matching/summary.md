# U.S. Patent Phrase to Phrase Matching  (2022)

**Modality:** text · **Task:** metric_learning · **Metric:** other · **Domain:** legal_tech · **Prize:** $25,000 · **Teams:** 1,889

This competition required scoring text similarity for patent phrase pairs, demanding precise metric alignment between cross-validation and the private leaderboard. Winning solutions utilized pre-trained transformer backbones enhanced with frozen embeddings and specialized heads, focusing on advanced regularization and optimized ensembling over sheer model size. The most critical technical insight was ensuring validation splits accurately mirrored the private test distribution by preventing anchor overlap, coupled with robust ensembling of diverse architectures.

---

**Tags:** [text](../../by_modality/text.md) · [metric_learning](../../by_task/metric_learning.md) · [other](../../by_metric/other.md) · [legal_tech](../../by_domain/legal_tech.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_xx_314320](solutions/rank_xx_314320/solution.md)

The competition focused on matching patent phrase pairs and scoring text similarity, demanding precise alignment between cross-validation and private leaderboard metrics. Winning approaches predominantly leveraged pre-trained transformer backbones enhanced with frozen embeddings, auxiliary target grouping, and specialized heads like Bi-LSTMs or prompt-based classifiers. Success hinged on advanced training regularization, OOF-driven feature engineering, and mathematically optimized ensembling strategies rather than raw model scaling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jhoward-getting-started-with-nlp-for-absolute-beginners](notebooks/votes_01_jhoward-getting-started-with-nlp-for-absolute-beginners/getting-started-with-nlp-for-absolute-beginners.ipynb)
- [votes_02_jhoward-iterate-like-a-grandmaster](notebooks/votes_02_jhoward-iterate-like-a-grandmaster/iterate-like-a-grandmaster.ipynb)
- [votes_03_yasufuminakama-pppm-deberta-v3-large-baseline-w-w-b-train](notebooks/votes_03_yasufuminakama-pppm-deberta-v3-large-baseline-w-w-b-train/pppm-deberta-v3-large-baseline-w-w-b-train.ipynb)
- [votes_04_yasufuminakama-pppm-deberta-v3-large-baseline-inference](notebooks/votes_04_yasufuminakama-pppm-deberta-v3-large-baseline-inference/pppm-deberta-v3-large-baseline-inference.ipynb)
- [votes_05_ksork6s4-uspppm-bert-for-patents-baseline-inference](notebooks/votes_05_ksork6s4-uspppm-bert-for-patents-baseline-inference/uspppm-bert-for-patents-baseline-inference.ipynb)
- [votes_06_ksork6s4-uspppm-bert-for-patents-baseline-train](notebooks/votes_06_ksork6s4-uspppm-bert-for-patents-baseline-train/uspppm-bert-for-patents-baseline-train.ipynb)
- [votes_07_gaozhao-a-simple-ensemble-of-two](notebooks/votes_07_gaozhao-a-simple-ensemble-of-two/a-simple-ensemble-of-two.ipynb)
- [votes_08_renokan-2-deberta-1-roberta-analysis-and-using](notebooks/votes_08_renokan-2-deberta-1-roberta-analysis-and-using/2-deberta-1-roberta-analysis-and-using.ipynb)
- [votes_09_luaubrey-uspppm-inference](notebooks/votes_09_luaubrey-uspppm-inference/uspppm-inference.ipynb)
- [votes_10_vikazrajpurohit-deberta-v3-large-transformer-head](notebooks/votes_10_vikazrajpurohit-deberta-v3-large-transformer-head/deberta-v3-large-transformer-head.ipynb)

The community's top notebooks span educational tutorials on rapid prototyping with DeBERTa-v3 to advanced baselines and inference pipelines that leverage custom attention pooling, domain-specific context injection via CPC codes, and robust cross-validation strategies for regression tasks. Contributors emphasize the critical importance of validation splits that mirror private test distributions by preventing anchor overlap, effective ensembling of diverse transformer architectures, and practical engineering tricks such as dynamic sequence lengths, output clipping, and careful DataFrame index management.
