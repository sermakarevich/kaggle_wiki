# Bristol-Myers Squibb – Molecular Translation (2021)

**Modality:** image · **Task:** generation · **Metric:** other · **Domain:** cheminformatics · **Prize:** $50,000 · **Teams:** 874

This competition required translating molecular structure images into valid InChI strings, a task solved using sequence-to-sequence models. Winning solutions utilized transformer-based vision architectures and CNN-encoder/decoder hybrids, often combined through strategic ensembling. The most critical technical insight was that success hinged not on raw model confidence, but on robust post-processing pipelines that enforced chemical validity using tools like RDKit.

---

**Tags:** [image](../../by_modality/image.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [cheminformatics](../../by_domain/cheminformatics.md) · [2021](../../by_year/2021.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_12](solutions/rank_12/solution.md)

This competition focused on molecular image captioning, requiring models to translate chemical structure images into valid InChI strings. Winning approaches predominantly leveraged transformer-based vision architectures and CNN-encoder/decoder hybrids, heavily relying on RDKit-based chemical validation to filter and correct invalid predictions. Success was largely driven by strategic ensembling, progressive resolution training, pseudo-labeling, and post-processing pipelines that prioritized chemical validity over raw model confidence.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yasufuminakama-inchi-resnet-lstm-with-attention-starter](notebooks/votes_01_yasufuminakama-inchi-resnet-lstm-with-attention-starter/inchi-resnet-lstm-with-attention-starter.ipynb)
- [votes_02_yasufuminakama-inchi-resnet-lstm-with-attention-inference](notebooks/votes_02_yasufuminakama-inchi-resnet-lstm-with-attention-inference/inchi-resnet-lstm-with-attention-inference.ipynb)
- [votes_03_yasufuminakama-inchi-preprocess-2](notebooks/votes_03_yasufuminakama-inchi-preprocess-2/inchi-preprocess-2.ipynb)
- [votes_04_ihelon-molecular-translation-exploratory-data-analysis](notebooks/votes_04_ihelon-molecular-translation-exploratory-data-analysis/molecular-translation-exploratory-data-analysis.ipynb)
- [votes_05_pasewark-pytorch-resnet-lstm-with-attention](notebooks/votes_05_pasewark-pytorch-resnet-lstm-with-attention/pytorch-resnet-lstm-with-attention.ipynb)
- [votes_06_dschettler8845-bms-efficientnetv2-tpu-e2e-pipeline-in-3hrs](notebooks/votes_06_dschettler8845-bms-efficientnetv2-tpu-e2e-pipeline-in-3hrs/bms-efficientnetv2-tpu-e2e-pipeline-in-3hrs.ipynb)
- [votes_07_markwijkhuizen-tensorflow-tpu-training-baseline-lb-16-92](notebooks/votes_07_markwijkhuizen-tensorflow-tpu-training-baseline-lb-16-92/tensorflow-tpu-training-baseline-lb-16-92.ipynb)
- [votes_08_kozodoi-efficientnet-multi-layer-lstm-training](notebooks/votes_08_kozodoi-efficientnet-multi-layer-lstm-training/efficientnet-multi-layer-lstm-training.ipynb)
- [votes_09_kozodoi-efficientnet-multi-layer-lstm-inference](notebooks/votes_09_kozodoi-efficientnet-multi-layer-lstm-inference/efficientnet-multi-layer-lstm-inference.ipynb)
- [votes_10_tugstugi-batched-beam-search-inference](notebooks/votes_10_tugstugi-batched-beam-search-inference/batched-beam-search-inference.ipynb)

The community's top-voted notebooks primarily focus on building and deploying sequence-to-sequence baselines for molecular image captioning, utilizing CNN encoders (ResNet, EfficientNet) paired with LSTM decoders and Bahdanau attention. They cover the full pipeline from exploratory data analysis and custom InChI tokenization to optimized training loops on GPUs and TPUs, alongside robust inference strategies like greedy decoding and batched beam search. Key takeaways include handling dataset-specific image rotations, implementing custom tf.data pipelines for hardware acceleration, and managing variable-length chemical sequences through padding and packed sequences.
