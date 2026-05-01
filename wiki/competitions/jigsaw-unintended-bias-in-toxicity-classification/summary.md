# Jigsaw Unintended Bias in Toxicity Classification (2019)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** content_moderation · **Prize:** $65,000 · **Teams:** 3,165

This competition required classifying toxic comments, demanding high accuracy while explicitly addressing unintended bias. Winning solutions centered on fine-tuning large transformer models like BERT and GPT-2, combined with advanced training techniques such as target discretization and negative down-sampling. The most critical insight was the necessity of integrating fairness-aware methods and sophisticated ensembling strategies to maximize the AUC while ensuring subgroup parity.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [content_moderation](../../by_domain/content_moderation.md) · [2019](../../by_year/2019.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This competition centered on toxic comment classification, where winning approaches heavily relied on fine-tuning transformer architectures (BERT, GPT-2, XLNet) alongside traditional ML and RNN baselines. Top solutions consistently employed advanced training tricks like target discretization, negative down-sampling, and custom mimic losses, culminating in sophisticated ensembling strategies such as power geometric blending, rank averaging, and Optuna-optimized weight tuning to maximize AUC and subgroup fairness metrics.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_yuval6967-toxic-bert-plain-vanila](notebooks/votes_02_yuval6967-toxic-bert-plain-vanila/toxic-bert-plain-vanila.ipynb)
- [votes_03_bminixhofer-simple-lstm-pytorch-version](notebooks/votes_03_bminixhofer-simple-lstm-pytorch-version/simple-lstm-pytorch-version.ipynb)
- [votes_04_kunwar31-simple-lstm-with-identity-parameters-fastai](notebooks/votes_04_kunwar31-simple-lstm-with-identity-parameters-fastai/simple-lstm-with-identity-parameters-fastai.ipynb)
- [votes_05_abhishek-pytorch-bert-inference](notebooks/votes_05_abhishek-pytorch-bert-inference/pytorch-bert-inference.ipynb)
- [votes_06_chriscc-jigsaw-starter-blend](notebooks/votes_06_chriscc-jigsaw-starter-blend/jigsaw-starter-blend.ipynb)
- [votes_07_dborkan-benchmark-kernel](notebooks/votes_07_dborkan-benchmark-kernel/benchmark-kernel.ipynb)
- [votes_08_christofhenkel-how-to-preprocessing-for-glove-part2-usage](notebooks/votes_08_christofhenkel-how-to-preprocessing-for-glove-part2-usage/how-to-preprocessing-for-glove-part2-usage.ipynb)
- [votes_09_christofhenkel-keras-baseline-lstm-attention-5-fold](notebooks/votes_09_christofhenkel-keras-baseline-lstm-attention-5-fold/keras-baseline-lstm-attention-5-fold.ipynb)
- [votes_10_christofhenkel-bert-embeddings-lstm](notebooks/votes_10_christofhenkel-bert-embeddings-lstm/bert-embeddings-lstm.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines for toxicity classification using bidirectional LSTMs and BERT architectures, heavily leveraging multi-task learning with auxiliary bias targets. Authors consistently emphasize fairness-aware techniques, such as identity-based sample weighting and subgroup metric evaluation, alongside practical training optimizations like checkpoint averaging, mixed precision, and dynamic sequence bucketing. The collective work demonstrates a strong preference for pre-trained word embeddings (GloVe, Crawl, FastText) and straightforward ensembling strategies to stabilize predictions and mitigate unintended bias.
