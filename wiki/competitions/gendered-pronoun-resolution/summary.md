# Gendered Pronoun Resolution (2019)

**Modality:** text · **Task:** classification · **Metric:** logloss · **Domain:** nlp_coreference · **Prize:** $25,000 · **Teams:** 838

The Gendered Pronoun Resolution competition required classifying the antecedent of pronouns in noisy, crowd-sourced text. Winning solutions utilized large pre-trained language models, primarily BERT variants, combined with heavy ensembling and generalization techniques rather than deep hyperparameter tuning. The most critical technical insight was the necessity of integrating external coreference signals and custom output layers to improve representation quality beyond standard fine-tuning.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [nlp_coreference](../../by_domain/nlp_coreference.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_22](solutions/rank_22/solution.md)
- [rank_26](solutions/rank_26/solution.md)

The Gendered Pronoun Resolution (GAP) competition focused on disambiguating pronoun antecedents in noisy, crowd-sourced text. Winning approaches predominantly leveraged large pre-trained language models (primarily BERT variants) combined with strategic architectural modifications, extensive cross-validation, and heavy ensembling to mitigate model instability and label noise. Rather than relying on hyperparameter tuning, top solutions emphasized generalization techniques, custom output layers, and leveraging external datasets or coreference signals to improve representation quality.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_mateiionita-taming-the-bert-a-baseline](notebooks/votes_01_mateiionita-taming-the-bert-a-baseline/taming-the-bert-a-baseline.ipynb)
- [votes_02_kashnitsky-simple-logistic-regression-bert-0-27-lb](notebooks/votes_02_kashnitsky-simple-logistic-regression-bert-0-27-lb/simple-logistic-regression-bert-0-27-lb.ipynb)
- [votes_03_chanhu-bert-score-layer-lb-0-475](notebooks/votes_03_chanhu-bert-score-layer-lb-0-475/bert-score-layer-lb-0-475.ipynb)
- [votes_04_keyit92-coref-by-mlp-cnn-coattention](notebooks/votes_04_keyit92-coref-by-mlp-cnn-coattention/coref-by-mlp-cnn-coattention.ipynb)
- [votes_05_ceshine-pytorch-bert-baseline-public-score-0-54](notebooks/votes_05_ceshine-pytorch-bert-baseline-public-score-0-54/pytorch-bert-baseline-public-score-0-54.ipynb)
- [votes_06_ceshine-pytorch-bert-endpointspanextractor-kfold](notebooks/votes_06_ceshine-pytorch-bert-endpointspanextractor-kfold/pytorch-bert-endpointspanextractor-kfold.ipynb)
- [votes_07_eliseygusev-perfect-lb-score-in-5-lines-of-code-1](notebooks/votes_07_eliseygusev-perfect-lb-score-in-5-lines-of-code-1/perfect-lb-score-in-5-lines-of-code-1.ipynb)
- [votes_08_shujian-ml-model-example-with-train-test](notebooks/votes_08_shujian-ml-model-example-with-train-test/ml-model-example-with-train-test.ipynb)
- [votes_09_mateiionita-visualizing-bert-embeddings-with-t-sne](notebooks/votes_09_mateiionita-visualizing-bert-embeddings-with-t-sne/visualizing-bert-embeddings-with-t-sne.ipynb)
- [votes_10_keyit92-end2end-coref-resolution-by-attention-rnn](notebooks/votes_10_keyit92-end2end-coref-resolution-by-attention-rnn/end2end-coref-resolution-by-attention-rnn.ipynb)

The community's top-voted notebooks primarily establish strong baselines for the GAP coreference resolution task by leveraging frozen or lightly fine-tuned BERT embeddings alongside traditional machine learning and deep learning architectures. Authors extensively experiment with feature engineering techniques, including hand-crafted positional/distance metrics, dependency parsing features, and custom token tagging strategies. Additionally, several notebooks explore architectural variations like MLPs, CNNs, coattention mechanisms, and RNNs, while others provide practical utilities for data visualization and submission formatting.
