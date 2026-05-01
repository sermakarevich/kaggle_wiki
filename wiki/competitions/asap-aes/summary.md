# The Hewlett Foundation: Automated Essay Scoring (2012)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** education · **Prize:** $100,000 · **Teams:** 153

This competition challenged participants to build models for Automated Essay Scoring, requiring the classification and grading of written essays based on quality and coherence. Winning approaches leveraged a spectrum of techniques, from classical machine learning pipelines using TF-IDF to modern deep learning architectures like BERT and LSTMs. The most critical technical insight was the necessity of combining robust semantic feature extraction with advanced sequence models and rigorous evaluation using metrics like quadratic Cohen's Kappa.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [education](../../by_domain/education.md) · [2012](../../by_year/2012.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided writeup contains no technical details, methodology, or competition context, consisting solely of a title and a greeting. Consequently, no specific modeling strategies, data pipelines, or experimental approaches can be characterized from the input.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_soumya9977-autograding-using-lstm-tf-keras](notebooks/votes_01_soumya9977-autograding-using-lstm-tf-keras/autograding-using-lstm-tf-keras.ipynb)
- [votes_02_dodger23-automated-content-grading](notebooks/votes_02_dodger23-automated-content-grading/automated-content-grading.ipynb)
- [votes_03_irfanmansuri-the-havelett-foundation-automated-scoring](notebooks/votes_03_irfanmansuri-the-havelett-foundation-automated-scoring/the-havelett-foundation-automated-scoring.ipynb)
- [votes_04_mpwolke-hewlett-foundation-essay-scoring](notebooks/votes_04_mpwolke-hewlett-foundation-essay-scoring/hewlett-foundation-essay-scoring.ipynb)
- [votes_05_ktgiahieu-llms-chatgpt-grade-aes](notebooks/votes_05_ktgiahieu-llms-chatgpt-grade-aes/llms-chatgpt-grade-aes.ipynb)
- [votes_06_raviiloveyou-sbert-aes](notebooks/votes_06_raviiloveyou-sbert-aes/sbert-aes.ipynb)
- [votes_07_misgna-multilayer-perceptron-for-automated-essay-scoring](notebooks/votes_07_misgna-multilayer-perceptron-for-automated-essay-scoring/multilayer-perceptron-for-automated-essay-scoring.ipynb)
- [votes_08_iamadisharma-notebooke702f5e094](notebooks/votes_08_iamadisharma-notebooke702f5e094/notebooke702f5e094.ipynb)
- [votes_09_nandaprasetia-automated-essay-scoring-lstm-classification](notebooks/votes_09_nandaprasetia-automated-essay-scoring-lstm-classification/automated-essay-scoring-lstm-classification.ipynb)
- [votes_10_nandaprasetia-automated-essay-scoring-mlp-regression](notebooks/votes_10_nandaprasetia-automated-essay-scoring-mlp-regression/automated-essay-scoring-mlp-regression.ipynb)

The community's top-voted notebooks primarily establish robust baselines for automated essay scoring, ranging from classical machine learning and traditional NLP pipelines to modern deep learning architectures like LSTMs, MLPs, and BERT. Contributors emphasize rigorous data preprocessing, semantic feature extraction (Word2Vec, TF-IDF, SBERT), and careful evaluation using quadratic Cohen's Kappa alongside regression metrics. Several notebooks also explore innovative approaches such as prompt-specific normalization, few-shot LLM grading, and hybrid sequence models with attention mechanisms.
