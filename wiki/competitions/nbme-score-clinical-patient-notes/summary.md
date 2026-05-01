# NBME - Score Clinical Patient Notes (2022)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** medical_nlp · **Prize:** $50,000 · **Teams:** 1,471

The competition required multi-label token classification of medical abbreviations within sparse, noisy clinical patient notes. Winning solutions utilized transformer backbones like DeBERTa, enhanced by semi-supervised pseudo-labeling and domain-adaptive pretraining to manage limited labeled data. Success was critically dependent on meticulous post-processing of token offsets and boundaries, coupled with careful character-level ensembling.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_nlp](../../by_domain/medical_nlp.md) · [2022](../../by_year/2022.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_18](solutions/rank_18/solution.md)
- [rank_20](solutions/rank_20/solution.md)

The NBME clinical patient notes competition focused on multi-label token classification for medical abbreviations within sparse, noisy clinical text. Winning approaches universally leveraged transformer backbones (primarily DeBERTa variants) combined with semi-supervised pseudo-labeling and domain-adaptive pretraining to overcome limited labeled data. Success hinged on robust validation strategies, meticulous tokenizer offset and boundary post-processing, and carefully weighted character-level ensembling rather than complex architectural stacking.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yasufuminakama-nbme-deberta-base-baseline-train](notebooks/votes_01_yasufuminakama-nbme-deberta-base-baseline-train/nbme-deberta-base-baseline-train.ipynb)
- [votes_02_yasufuminakama-nbme-deberta-base-baseline-inference](notebooks/votes_02_yasufuminakama-nbme-deberta-base-baseline-inference/nbme-deberta-base-baseline-inference.ipynb)
- [votes_03_theoviel-roberta-strikes-back](notebooks/votes_03_theoviel-roberta-strikes-back/roberta-strikes-back.ipynb)
- [votes_04_motloch-nbme-ensemble-debertas](notebooks/votes_04_motloch-nbme-ensemble-debertas/nbme-ensemble-debertas.ipynb)
- [votes_05_thanhns-deberta-v3-large-0-883-lb](notebooks/votes_05_thanhns-deberta-v3-large-0-883-lb/deberta-v3-large-0-883-lb.ipynb)
- [votes_06_odins0n-nbme-detailed-eda](notebooks/votes_06_odins0n-nbme-detailed-eda/nbme-detailed-eda.ipynb)
- [votes_07_librauee-train-deberta-v3-large-baseline](notebooks/votes_07_librauee-train-deberta-v3-large-baseline/train-deberta-v3-large-baseline.ipynb)
- [votes_08_librauee-infer-deberta-v3-large-baseline](notebooks/votes_08_librauee-infer-deberta-v3-large-baseline/infer-deberta-v3-large-baseline.ipynb)
- [votes_09_lunapandachan-nbme-pseudo-label-making](notebooks/votes_09_lunapandachan-nbme-pseudo-label-making/nbme-pseudo-label-making.ipynb)
- [votes_10_nbroad-qa-ner-hybrid-infer-nbme](notebooks/votes_10_nbroad-qa-ner-hybrid-infer-nbme/qa-ner-hybrid-infer-nbme.ipynb)

The top-voted notebooks collectively cover exploratory data analysis, training baselines, and inference pipelines for clinical note span extraction. They heavily rely on transformer architectures like DeBERTa (base, large, v3) and RoBERTa, emphasizing rigorous data cleaning, dynamic sequence length calculation, and precise token-to-character offset mapping. The community also explores advanced techniques such as differential learning rates, pseudo-labeling, and multi-model ensembling to optimize span detection metrics.
