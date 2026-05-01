# Coleridge Initiative - Show US the Data  (2021)

**Modality:** text · **Task:** metric_learning · **Metric:** other · **Domain:** nlp_text_matching · **Prize:** $90,000 · **Teams:** 1,610

This competition required extracting dataset names from academic text, a task best addressed by hybrid pipelines combining deep metric learning with sophisticated rule-based heuristics. Winning solutions avoided simple string matching by leveraging heavy label augmentation, semantic context similarity, or advanced pattern extraction techniques. The most critical insight was that robust post-processing, utilizing frequency thresholds and keyword filtering, was essential for maximizing performance and eliminating false positives.

---

**Tags:** [text](../../by_modality/text.md) · [metric_learning](../../by_task/metric_learning.md) · [other](../../by_metric/other.md) · [nlp_text_matching](../../by_domain/nlp_text_matching.md) · [2021](../../by_year/2021.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition focused on extracting dataset names from academic text, with top solutions diverging between end-to-end transformer approaches and hybrid rule-based pipelines. Winning strategies largely bypassed direct string matching, instead leveraging heavy label augmentation, deep metric learning, semantic context similarity, or Schwartz-Hearst pattern extraction to identify citations. Post-processing via frequency thresholds and keyword heuristics proved consistently critical for filtering spurious matches and maximizing leaderboard scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_prashansdixit-coleridge-initiative-eda-baseline-model](notebooks/votes_01_prashansdixit-coleridge-initiative-eda-baseline-model/coleridge-initiative-eda-baseline-model.ipynb)
- [votes_02_tungmphung-coleridge-matching-bert-ner](notebooks/votes_02_tungmphung-coleridge-matching-bert-ner/coleridge-matching-bert-ner.ipynb)
- [votes_03_tungmphung-pytorch-bert-for-named-entity-recognition](notebooks/votes_03_tungmphung-pytorch-bert-for-named-entity-recognition/pytorch-bert-for-named-entity-recognition.ipynb)
- [votes_04_mlconsult-score-57ish-with-additional-govt-datasets](notebooks/votes_04_mlconsult-score-57ish-with-additional-govt-datasets/score-57ish-with-additional-govt-datasets.ipynb)
- [votes_05_chienhsianghung-external-datasets-matching-mlm](notebooks/votes_05_chienhsianghung-external-datasets-matching-mlm/external-datasets-matching-mlm.ipynb)
- [votes_06_chienhsianghung-external-datasets-matching-mlmv4](notebooks/votes_06_chienhsianghung-external-datasets-matching-mlmv4/external-datasets-matching-mlmv4.ipynb)
- [votes_07_josephassaker-coleridge-initiative-eda-na-ve-submission](notebooks/votes_07_josephassaker-coleridge-initiative-eda-na-ve-submission/coleridge-initiative-eda-na-ve-submission.ipynb)
- [votes_08_chienhsianghung-additional-datasets-mlmv4](notebooks/votes_08_chienhsianghung-additional-datasets-mlmv4/additional-datasets-mlmv4.ipynb)
- [votes_09_thanish-bert-for-token-classification-ner-tutorial](notebooks/votes_09_thanish-bert-for-token-classification-ner-tutorial/bert-for-token-classification-ner-tutorial.ipynb)
- [votes_10_mlconsult-isin-big-dataset](notebooks/votes_10_mlconsult-isin-big-dataset/isin-big-dataset.ipynb)

The top-voted notebooks for the Coleridge Initiative competition primarily establish strong rule-based baselines through exact string matching and external dataset augmentation, alongside hybrid pipelines that blend these heuristics with transformer-based models. Contributors extensively explore BERT architectures for Named Entity Recognition and Masked Language Modeling, emphasizing techniques like overlapping sentence chunking, Jaccard similarity filtering, and custom tokenization alignment. The community also provides foundational EDA and educational tutorials on adapting pre-trained models for span-based label extraction in scientific text.
