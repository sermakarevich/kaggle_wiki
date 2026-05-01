# Google QUEST Q&A Labeling (2019)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** nlp_qa · **Prize:** $25,000 · **Teams:** 1,571

This competition required predicting ordinal and multi-label targets from text, demanding advanced NLP classification techniques. Winning solutions utilized diverse ensembles of transformer models (BERT, RoBERTa, XLNet) combined with specialized training strategies like pseudo-labeling and binary-encoded target representations. The most critical insight was the necessity of sophisticated post-processing techniques, including discretization and advanced blending, to maximize the rank correlation metric.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [nlp_qa](../../by_domain/nlp_qa.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_127480](solutions/rank_xx_127480/solution.md)

This competition focused on predicting ordinal and multi-label targets from text data, with top solutions heavily relying on transformer-based architectures and careful handling of label distributions. Winning approaches consistently leveraged diverse ensembles of BERT, RoBERTa, and XLNet variants, combined with specialized training strategies like pseudo-labeling, dynamic sequence handling, and binary-encoded target representations. Post-processing techniques such as discretization, threshold clipping, and advanced blending methods proved critical for maximizing leaderboard scores.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_akensert-quest-bert-base-tf2-0](notebooks/votes_01_akensert-quest-bert-base-tf2-0/quest-bert-base-tf2-0.ipynb)
- [votes_02_abhishek-distilbert-use-features-oof](notebooks/votes_02_abhishek-distilbert-use-features-oof/distilbert-use-features-oof.ipynb)
- [votes_03_khoongweihao-bert-base-tf2-0-minimalistic-iii](notebooks/votes_03_khoongweihao-bert-base-tf2-0-minimalistic-iii/bert-base-tf2-0-minimalistic-iii.ipynb)
- [votes_04_nxrprime-bert-base-pretrained-models](notebooks/votes_04_nxrprime-bert-base-pretrained-models/bert-base-pretrained-models.ipynb)
- [votes_05_ddanevskyi-1st-place-solution](notebooks/votes_05_ddanevskyi-1st-place-solution/1st-place-solution.ipynb)
- [votes_06_abhinand05-bert-for-humans-tutorial-baseline-version-2](notebooks/votes_06_abhinand05-bert-for-humans-tutorial-baseline-version-2/bert-for-humans-tutorial-baseline-version-2.ipynb)
- [votes_07_abazdyrev-use-features-oof](notebooks/votes_07_abazdyrev-use-features-oof/use-features-oof.ipynb)
- [votes_08_codename007-start-from-here-quest-complete-eda-fe](notebooks/votes_08_codename007-start-from-here-quest-complete-eda-fe/start-from-here-quest-complete-eda-fe.ipynb)
- [votes_09_mobassir-jigsaw-google-q-a-eda](notebooks/votes_09_mobassir-jigsaw-google-q-a-eda/jigsaw-google-q-a-eda.ipynb)
- [votes_10_idv2005-pytorch-bert-baseline](notebooks/votes_10_idv2005-pytorch-bert-baseline/pytorch-bert-baseline.ipynb)

The community's top-voted notebooks primarily focus on fine-tuning pre-trained transformer models (BERT, DistilBERT, RoBERTa, BART) and leveraging sentence embeddings (USE) for multi-target text regression and classification. They emphasize robust cross-validation strategies, custom tokenization with dynamic sequence trimming, and advanced post-processing techniques like rank transformation and distribution matching. Additionally, several notebooks provide foundational EDA pipelines and traditional ML baselines (MLP, ElasticNet) to establish strong performance benchmarks.
