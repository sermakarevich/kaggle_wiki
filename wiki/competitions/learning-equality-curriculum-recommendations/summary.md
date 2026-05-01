# Learning Equality - Curriculum Recommendations (2022)

**Modality:** tabular · **Task:** classification · **Metric:** f1 · **Domain:** education · **Prize:** $55,000 · **Teams:** 1,057

The competition required classifying and recommending educational content by matching topics to relevant curriculum material. Winning solutions implemented a two-stage retrieve-then-rerank pipeline, using multilingual transformer embeddings for initial candidate selection followed by gradient-boosted models for precise ranking. The most critical technical insight was the necessity of sophisticated post-processing and feature engineering, such as dynamic thresholding and combining dense embeddings with traditional features, to maximize performance and bridge validation-to-leaderboard discrepancies.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [f1](../../by_metric/f1.md) · [education](../../by_domain/education.md) · [2022](../../by_year/2022.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_31](solutions/rank_31/solution.md)
- [rank_xx_372384](solutions/rank_xx_372384/solution.md)

The competition focused on curriculum recommendation, requiring models to accurately match educational topics with relevant content. Winning approaches predominantly utilized a two-stage retrieve-then-rerank pipeline, leveraging multilingual transformer embeddings (often trained with metric learning losses like ArcFace or InfoNCE) for initial candidate retrieval, followed by gradient-boosted decision trees or fine-tuned classifiers for precise ranking. Success heavily depended on robust text formatting, strategic feature engineering, and sophisticated post-processing techniques like dynamic thresholding and probability gap analysis to bridge validation-to-leaderboard gaps.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yuiwai-lecr-stsb-roberta-base](notebooks/votes_01_yuiwai-lecr-stsb-roberta-base/lecr-stsb-roberta-base.ipynb)
- [votes_02_yuiwai-all-minilm-l6-v2-tuning-model-add](notebooks/votes_02_yuiwai-all-minilm-l6-v2-tuning-model-add/all-minilm-l6-v2-tuning-model-add.ipynb)
- [votes_03_karakasatarik-0-459-single-model-inference-w-postprocessing](notebooks/votes_03_karakasatarik-0-459-single-model-inference-w-postprocessing/0-459-single-model-inference-w-postprocessing.ipynb)
- [votes_04_ragnar123-lecr-inference-p](notebooks/votes_04_ragnar123-lecr-inference-p/lecr-inference-p.ipynb)
- [votes_05_hasanbasriakcay-learning-equality-eda-fe-modeling](notebooks/votes_05_hasanbasriakcay-learning-equality-eda-fe-modeling/learning-equality-eda-fe-modeling.ipynb)
- [votes_06_ragnar123-lecr-unsupervised-train-set-public](notebooks/votes_06_ragnar123-lecr-unsupervised-train-set-public/lecr-unsupervised-train-set-public.ipynb)
- [votes_07_kojimar-retriever-ensemble](notebooks/votes_07_kojimar-retriever-ensemble/retriever-ensemble.ipynb)
- [votes_08_ragnar123-lecr-xlm-roberta-base-baseline](notebooks/votes_08_ragnar123-lecr-xlm-roberta-base-baseline/lecr-xlm-roberta-base-baseline.ipynb)
- [votes_09_takamichitoda-lecr-simple-unsupervised-baseline](notebooks/votes_09_takamichitoda-lecr-simple-unsupervised-baseline/lecr-simple-unsupervised-baseline.ipynb)
- [votes_10_jamiealexandre-tips-and-recommendations-from-hosts](notebooks/votes_10_jamiealexandre-tips-and-recommendations-from-hosts/tips-and-recommendations-from-hosts.ipynb)

The community's top-voted notebooks predominantly implement two-stage retrieval pipelines that combine unsupervised dense embeddings with supervised reranking, alongside robust baseline training recipes using multilingual transformers like XLM-RoBERTa and MPNet. Many contributors emphasize practical inference optimizations, such as GPU-accelerated KNN, dynamic padding, language filtering, and threshold tuning, to balance speed and accuracy. Several notebooks also provide comprehensive EDA and feature engineering strategies, leveraging TF-IDF, NMF, spaCy linguistic features, and license constraints to establish strong zero-shot and supervised baselines.
