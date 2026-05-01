# Feedback Prize - Evaluating Student Writing (2021)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** education_nlp · **Prize:** $160,000 · **Teams:** 2,058

The competition required classifying and detecting overlapping or sequential text spans within educational documents. Winning solutions combined long-context transformer ensembles with sophisticated post-processing pipelines, utilizing techniques like Weighted Box Fusion and entity-level range averaging. The most critical insight was that success relied less on novel architecture and more on robust feature engineering, careful handling of tokenizer edge cases, and precise alignment of token-level predictions to the span-based evaluation metric.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [education_nlp](../../by_domain/education_nlp.md) · [2021](../../by_year/2021.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_308992](solutions/rank_xx_308992/solution.md)

This competition focused on text span detection and discourse structure recognition, requiring models to accurately identify and classify overlapping or sequential text segments within long documents. Winning approaches predominantly combined long-context transformer ensembles with sophisticated post-processing pipelines, leveraging techniques like entity-level range averaging, Weighted Box Fusion, and stacking frameworks to refine token-level predictions into coherent spans. Success heavily depended on handling tokenizer edge cases, extending sequence lengths, and engineering span-specific features rather than relying solely on architectural changes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-tensorflow-longformer-ner-cv-0-633](notebooks/votes_01_cdeotte-tensorflow-longformer-ner-cv-0-633/tensorflow-longformer-ner-cv-0-633.ipynb)
- [votes_02_abhishek-two-longformers-are-better-than-1](notebooks/votes_02_abhishek-two-longformers-are-better-than-1/two-longformers-are-better-than-1.ipynb)
- [votes_03_cdeotte-pytorch-bigbird-ner-cv-0-615](notebooks/votes_03_cdeotte-pytorch-bigbird-ner-cv-0-615/pytorch-bigbird-ner-cv-0-615.ipynb)
- [votes_04_erikbruin-nlp-on-student-writing-eda](notebooks/votes_04_erikbruin-nlp-on-student-writing-eda/nlp-on-student-writing-eda.ipynb)
- [votes_05_librauee-infer-fast-ensemble-models](notebooks/votes_05_librauee-infer-fast-ensemble-models/infer-fast-ensemble-models.ipynb)
- [votes_06_fxalll-0-690-try-better-parameters](notebooks/votes_06_fxalll-0-690-try-better-parameters/0-690-try-better-parameters.ipynb)
- [votes_07_lextoumbourou-feedback-prize-the-complete-overview](notebooks/votes_07_lextoumbourou-feedback-prize-the-complete-overview/feedback-prize-the-complete-overview.ipynb)
- [votes_08_julian3833-feedback-baseline-sentence-classifier-0-226](notebooks/votes_08_julian3833-feedback-baseline-sentence-classifier-0-226/feedback-baseline-sentence-classifier-0-226.ipynb)
- [votes_09_thedrcat-feedback-prize-huggingface-baseline-training](notebooks/votes_09_thedrcat-feedback-prize-huggingface-baseline-training/feedback-prize-huggingface-baseline-training.ipynb)
- [votes_10_chasembowers-sequence-postprocessing-v2-67-lb](notebooks/votes_10_chasembowers-sequence-postprocessing-v2-67-lb/sequence-postprocessing-v2-67-lb.ipynb)

The community's top-voted notebooks primarily focus on establishing strong baselines and inference pipelines for the Feedback Prize competition, heavily leveraging long-context transformer architectures like LongFormer, BigBird, and DeBERTa. Contributors extensively explore sequence labeling formulations (NER and sentence classification), implement robust post-processing and thresholding strategies, and experiment with feature engineering techniques such as external topic modeling and pseudo-labeling. Ensemble methods and careful offset mapping are consistently highlighted as critical for aligning token-level predictions with the competition's span-based evaluation metric.
