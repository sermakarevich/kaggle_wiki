# Deep Past Challenge - Translate Akkadian to English (2025)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** nlp_translation · **Prize:** $50,000 · **Teams:** 2,673

The competition required Akkadian-to-English machine translation from variable cuneiform sources, demanding robust handling of OCR errors and data scarcity. Winning solutions prioritized data-centric engineering, utilizing LLM-assisted OCR and synthetic data generation to stabilize training. The most critical technical insight was the combination of scaling ByT5 models with advanced decoding strategies like Minimum Bayes Risk (MBR) and rigorous post-processing.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [nlp_translation](../../by_domain/nlp_translation.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_24](solutions/rank_24/solution.md)

This competition focused on Akkadian-to-English machine translation, requiring models to accurately transliterate and translate cuneiform texts from highly variable PDFs and CSV sources. Winning approaches universally prioritized data-centric engineering over architectural complexity, leveraging extensive LLM-assisted OCR, synthetic data generation, and rigorous orthographic normalization to overcome severe data scarcity. Successful submissions consistently scaled ByT5 models, employed Minimum Bayes Risk or pairwise reward ensembling, and treated checkpoint selection and training duration with extreme caution to prevent format memorization and model collapse.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vitorhugobarbedo-lb-35-9-with-regex-corrections-public-model](notebooks/votes_01_vitorhugobarbedo-lb-35-9-with-regex-corrections-public-model/lb-35-9-with-regex-corrections-public-model.ipynb)
- [votes_02_qifeihhh666-dpc-starter-infer-add-sentencealign](notebooks/votes_02_qifeihhh666-dpc-starter-infer-add-sentencealign/dpc-starter-infer-add-sentencealign.ipynb)
- [votes_03_giovannyrodrguez-lb-35-9-ensembling-post-processing-baseline](notebooks/votes_03_giovannyrodrguez-lb-35-9-ensembling-post-processing-baseline/lb-35-9-ensembling-post-processing-baseline.ipynb)
- [votes_04_meenalsinha-hybrid-best-akkadian](notebooks/votes_04_meenalsinha-hybrid-best-akkadian/hybrid-best-akkadian.ipynb)
- [votes_05_takamichitoda-dpc-starter-train](notebooks/votes_05_takamichitoda-dpc-starter-train/dpc-starter-train.ipynb)
- [votes_06_jiexusheng20bz-byt-ensemble](notebooks/votes_06_jiexusheng20bz-byt-ensemble/byt-ensemble.ipynb)
- [votes_07_mattiaangeli-deep-pasta-mbr](notebooks/votes_07_mattiaangeli-deep-pasta-mbr/deep-pasta-mbr.ipynb)
- [votes_08_lgregory-akkadiam-exemple](notebooks/votes_08_lgregory-akkadiam-exemple/akkadiam-exemple.ipynb)
- [votes_09_anthonytherrien-byt-ensemble-script](notebooks/votes_09_anthonytherrien-byt-ensemble-script/byt-ensemble-script.ipynb)
- [votes_10_baidalinadilzhan-lb-35-2-ensemble](notebooks/votes_10_baidalinadilzhan-lb-35-2-ensemble/lb-35-2-ensemble.ipynb)

The community's top-voted notebooks primarily focus on inference optimization and ensemble decoding for Akkadian-to-English machine translation, heavily leveraging character-level models like ByT5. They emphasize advanced decoding strategies such as Minimum Bayes Risk (MBR) with chrF++, extensive regex-based post-processing, and hardware-aware optimizations (BF16, bucket batching, BetterTransformer). A smaller subset explores hybrid rule-neural pipelines, model weight averaging, and baseline training recipes with bidirectional augmentation.
