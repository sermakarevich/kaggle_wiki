# Tweet Sentiment Extraction (2020)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** nlp_sentiment · **Prize:** $15,000 · **Teams:** 2,225

The competition required predicting sentiment spans from noisy, space-variant tweet text using a Jaccard metric. Winning solutions utilized transformer fine-tuning combined with character-level probability stacking and custom loss functions to precisely capture boundary signals. The most critical insight was that success hinged on architectural diversity and rigorous data debugging rather than complex post-processing.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [nlp_sentiment](../../by_domain/nlp_sentiment.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_13](solutions/rank_13/solution.md)

The Tweet Sentiment Extraction competition focused on accurately predicting text spans from noisy, space-variant tweet data. Winning approaches heavily leveraged transformer fine-tuning combined with character-level probability stacking, custom tokenization/loss functions, and rigorous data debugging to correct systematic annotation bugs. Success relied less on complex post-processing and more on architectural diversity, precise boundary signal preservation, and strategic blending of OOF predictions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tanulsingh077-twitter-sentiment-extaction-analysis-eda-and-model](notebooks/votes_01_tanulsingh077-twitter-sentiment-extaction-analysis-eda-and-model/twitter-sentiment-extaction-analysis-eda-and-model.ipynb)
- [votes_02_faressayah-natural-language-processing-nlp-for-beginners](notebooks/votes_02_faressayah-natural-language-processing-nlp-for-beginners/natural-language-processing-nlp-for-beginners.ipynb)
- [votes_03_abhishek-roberta-inference-5-folds](notebooks/votes_03_abhishek-roberta-inference-5-folds/roberta-inference-5-folds.ipynb)
- [votes_04_cdeotte-tensorflow-roberta-0-705](notebooks/votes_04_cdeotte-tensorflow-roberta-0-705/tensorflow-roberta-0-705.ipynb)
- [votes_05_abhishek-bert-base-uncased-using-pytorch](notebooks/votes_05_abhishek-bert-base-uncased-using-pytorch/bert-base-uncased-using-pytorch.ipynb)
- [votes_06_vbmokin-tse2020-roberta-0-7175-prlb-outlier-analysis](notebooks/votes_06_vbmokin-tse2020-roberta-0-7175-prlb-outlier-analysis/tse2020-roberta-0-7175-prlb-outlier-analysis.ipynb)
- [votes_07_rftexas-nlp-cheatsheet-master-nlp](notebooks/votes_07_rftexas-nlp-cheatsheet-master-nlp/nlp-cheatsheet-master-nlp.ipynb)
- [votes_08_khoongweihao-tse2020-roberta-cnn-random-seed-distribution](notebooks/votes_08_khoongweihao-tse2020-roberta-cnn-random-seed-distribution/tse2020-roberta-cnn-random-seed-distribution.ipynb)
- [votes_09_abhishek-super-duper-fast-pytorch-tpu-kernel](notebooks/votes_09_abhishek-super-duper-fast-pytorch-tpu-kernel/super-duper-fast-pytorch-tpu-kernel.ipynb)
- [votes_10_parulpandey-eda-and-preprocessing-for-bert](notebooks/votes_10_parulpandey-eda-and-preprocessing-for-bert/eda-and-preprocessing-for-bert.ipynb)

The community's top-voted notebooks span a wide spectrum from foundational EDA and traditional scikit-learn baselines to advanced transformer-based span extraction pipelines using BERT and RoBERTa. Authors frequently reframe the extraction task as a question-answering problem, implement custom start/end token prediction heads, and leverage heuristic rules or logit averaging for robust inference. The collection also highlights practical engineering tricks like TPU acceleration, label smoothing, and systematic error analysis to debug sequence labeling models.
