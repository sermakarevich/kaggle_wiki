# StumbleUpon Evergreen Classification Challenge (2013)

**Modality:** text · **Task:** classification · **Metric:** auc · **Domain:** web_content · **Prize:** $5,000 · **Teams:** 624

This was a binary text classification challenge using web content, evaluated by AUC, where top baselines ranged from 0.75 to 0.88. Winning solutions combined advanced transformer models like BERT and RoBERTa with structured feature engineering from URL parsing and tabular methods. The most critical insight was the necessity of robust, optimized pipelines that systematically integrated pre-trained NLP embeddings with classical machine learning models.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [web_content](../../by_domain/web_content.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

This competition appears to be a binary classification task evaluated using the Area Under the Curve (AUC) metric, with baseline benchmarks ranging from approximately 0.75 to 0.88. The provided solution titles indicate that top-performing approaches heavily relied on neural network architectures and targeted benchmark-beating strategies to push performance beyond standard baselines.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_mks2192-stumbleupon-eda-and-model-baseline](notebooks/votes_01_mks2192-stumbleupon-eda-and-model-baseline/stumbleupon-eda-and-model-baseline.ipynb)
- [votes_02_adishah3103-stumbleupon-challenge-using-bert](notebooks/votes_02_adishah3103-stumbleupon-challenge-using-bert/stumbleupon-challenge-using-bert.ipynb)
- [votes_03_raviista-stumbleupon-art-of-eda](notebooks/votes_03_raviista-stumbleupon-art-of-eda/stumbleupon-art-of-eda.ipynb)
- [votes_04_prithvijaunjale-huggingface-accelerate-tpu-text-classification](notebooks/votes_04_prithvijaunjale-huggingface-accelerate-tpu-text-classification/huggingface-accelerate-tpu-text-classification.ipynb)
- [votes_05_sumeetsawant-stumble-upon-challenge-auc-private-lb-0-85](notebooks/votes_05_sumeetsawant-stumble-upon-challenge-auc-private-lb-0-85/stumble-upon-challenge-auc-private-lb-0-85.ipynb)
- [votes_06_aquibalikhan-tfidf-lr-84-auc](notebooks/votes_06_aquibalikhan-tfidf-lr-84-auc/tfidf-lr-84-auc.ipynb)
- [votes_07_danurahul-stumble-upon-challenge-precision-recall](notebooks/votes_07_danurahul-stumble-upon-challenge-precision-recall/stumble-upon-challenge-precision-recall.ipynb)
- [votes_08_mohamedelatillah-stumbleupon-evergreen-classification](notebooks/votes_08_mohamedelatillah-stumbleupon-evergreen-classification/stumbleupon-evergreen-classification.ipynb)
- [votes_09_razerspeed-bertforsequenceclassification-pytorch](notebooks/votes_09_razerspeed-bertforsequenceclassification-pytorch/bertforsequenceclassification-pytorch.ipynb)
- [votes_10_rahools-huggingface-bert-model](notebooks/votes_10_rahools-huggingface-bert-model/huggingface-bert-model.ipynb)

The top-voted notebooks for the StumbleUpon Evergreen classification competition primarily focus on establishing robust baselines using both tabular feature engineering and transformer-based text classification. The community heavily leverages pre-trained models like BERT, DistilBERT, and RoBERTa, often combined with classical approaches such as CatBoost and Logistic Regression. Key themes include systematic URL parsing, careful handling of unseen categories, and efficient training pipelines optimized for TPUs/GPUs.
