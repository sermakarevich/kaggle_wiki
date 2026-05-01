# TensorFlow 2.0 Question Answering (2019)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** nlp_qa · **Prize:** $50,000 · **Teams:** 1,233

This competition required fine-tuning transformer models, specifically BERT variants, for span-based question answering using raw text and candidate answers. Winning solutions focused on optimizing data handling through whole-word masking, hard negative sampling, and ensemble methods rather than novel model architectures. The most critical technical insight involves robust post-processing routines necessary to convert raw model logits into valid, token-level answer spans.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [nlp_qa](../../by_domain/nlp_qa.md) · [2019](../../by_year/2019.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)

This question-answering competition centered on fine-tuning transformer models (primarily BERT variants) on raw text and candidate answers, with a strong emphasis on data sampling, tokenization, and post-processing. Winning approaches consistently leveraged whole-word masking, hard negative sampling, and strategic threshold tuning, with top performers relying on ensembles of diverse model variants or sophisticated meta-feature blending rather than novel architectural changes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_prokaj-bert-joint-baseline-notebook](notebooks/votes_01_prokaj-bert-joint-baseline-notebook/bert-joint-baseline-notebook.ipynb)
- [votes_02_philculliton-using-tensorflow-2-0-w-bert-on-nq](notebooks/votes_02_philculliton-using-tensorflow-2-0-w-bert-on-nq/using-tensorflow-2-0-w-bert-on-nq.ipynb)
- [votes_03_mmmarchetti-tensorflow-2-0-bert-yes-no-answers](notebooks/votes_03_mmmarchetti-tensorflow-2-0-bert-yes-no-answers/tensorflow-2-0-bert-yes-no-answers.ipynb)
- [votes_04_mmmarchetti-bert-joint](notebooks/votes_04_mmmarchetti-bert-joint/bert-joint.ipynb)
- [votes_05_opanichev-tf2-0-qa-binary-classification-baseline](notebooks/votes_05_opanichev-tf2-0-qa-binary-classification-baseline/tf2-0-qa-binary-classification-baseline.ipynb)
- [votes_06_dimitreoliveira-using-tf-2-0-w-bert-on-nq-translated-to-tf2-0](notebooks/votes_06_dimitreoliveira-using-tf-2-0-w-bert-on-nq-translated-to-tf2-0/using-tf-2-0-w-bert-on-nq-translated-to-tf2-0.ipynb)
- [votes_07_ragnar123-exploratory-data-analysis-and-baseline](notebooks/votes_07_ragnar123-exploratory-data-analysis-and-baseline/exploratory-data-analysis-and-baseline.ipynb)
- [votes_08_seesee-submit-full](notebooks/votes_08_seesee-submit-full/submit-full.ipynb)
- [votes_09_sakami-tfqa-pytorch-baseline](notebooks/votes_09_sakami-tfqa-pytorch-baseline/tfqa-pytorch-baseline.ipynb)
- [votes_10_yihdarshieh-inference-use-hugging-face-models](notebooks/votes_10_yihdarshieh-inference-use-hugging-face-models/inference-use-hugging-face-models.ipynb)

The top-voted notebooks primarily focus on implementing inference and baseline pipelines for span-based question answering, heavily leveraging pre-trained BERT architectures adapted for TensorFlow 2 and PyTorch. They detail strategies for handling long documents through sliding windows and TFRecord batching, alongside robust post-processing routines to convert raw logits into valid token spans. A notable minority explores non-neural approaches using hand-crafted text similarity features and provides foundational exploratory data analysis on the dataset's severe class imbalance and token-index matching requirements.
