# The Learning Agency Lab - PII Data Detection (2024)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** education · **Prize:** $60,000 · **Teams:** 2,048

This competition focused on classifying and detecting Personally Identifiable Information (PII) within educational text. Winning approaches heavily relied on ensembling diverse DeBERTa variants trained on mixed synthetic and official data, complemented by rigorous rule-based postprocessing. The most critical technical insight was that bridging the cross-validation to leaderboard gap was achieved through meticulous data curation, probability scaling, and targeted regex corrections rather than novel architectures alone.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [education](../../by_domain/education.md) · [2024](../../by_year/2024.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)

This competition focused on detecting Personally Identifiable Information (PII) in educational text, where top solutions relied heavily on ensembling diverse DeBERTa variants trained on a mix of official and LLM-generated synthetic data. Winning approaches prioritized architectural diversification, rigorous rule-based postprocessing, and careful handling of tokenizer quirks over complex model modifications. Ultimately, bridging the cross-validation to leaderboard gap was achieved through meticulous data curation, probability scaling, and targeted regex corrections rather than novel architectures alone.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_lavrikovav-0-968-to-onnx-30-200-speedup-pii-inference](notebooks/votes_01_lavrikovav-0-968-to-onnx-30-200-speedup-pii-inference/0-968-to-onnx-30-200-speedup-pii-inference.ipynb)
- [votes_02_startalks-pii-detection-with-score-0-967](notebooks/votes_02_startalks-pii-detection-with-score-0-967/pii-detection-with-score-0-967.ipynb)
- [votes_03_awsaf49-pii-data-detection-kerasnlp-starter-notebook](notebooks/votes_03_awsaf49-pii-data-detection-kerasnlp-starter-notebook/pii-data-detection-kerasnlp-starter-notebook.ipynb)
- [votes_04_valentinwerner-915-deberta3base-training](notebooks/votes_04_valentinwerner-915-deberta3base-training/915-deberta3base-training.ipynb)
- [votes_05_nbroad-transformer-ner-baseline-lb-0-881](notebooks/votes_05_nbroad-transformer-ner-baseline-lb-0-881/transformer-ner-baseline-lb-0-881.ipynb)
- [votes_06_valentinwerner-915-deberta3base-inference](notebooks/votes_06_valentinwerner-915-deberta3base-inference/915-deberta3base-inference.ipynb)
- [votes_07_verracodeguacas-autotokenizer-driven-pii-tagging-pipeline](notebooks/votes_07_verracodeguacas-autotokenizer-driven-pii-tagging-pipeline/autotokenizer-driven-pii-tagging-pipeline.ipynb)
- [votes_08_qamarmath-ensemble-model-prediction-with-comprehensive-explo](notebooks/votes_08_qamarmath-ensemble-model-prediction-with-comprehensive-explo/ensemble-model-prediction-with-comprehensive-explo.ipynb)
- [votes_09_emiz6413-deberta-v3-single-model-lb-0-966](notebooks/votes_09_emiz6413-deberta-v3-single-model-lb-0-966/deberta-v3-single-model-lb-0-966.ipynb)
- [votes_10_samsay23-pii-notebook-generalization-with-score-0-966](notebooks/votes_10_samsay23-pii-notebook-generalization-with-score-0-966/pii-notebook-generalization-with-score-0-966.ipynb)

The community's top-voted notebooks primarily focus on optimizing inference pipelines and establishing robust baselines for token-level PII detection, heavily leveraging DeBERTa variants and custom tokenization strategies to handle subword alignment and trailing whitespace. Contributors emphasize weighted model ensembling, confidence thresholding on the 'O' class, and hybrid regex-based post-processing to maximize recall under a precision-heavy evaluation metric. Several notebooks also highlight advanced deployment techniques, including ONNX conversion, BFLOAT16 quantization, and KerasNLP/TensorFlow pipelines for memory-efficient training and inference.
