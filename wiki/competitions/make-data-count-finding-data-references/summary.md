# Make Data Count - Finding Data References (2025)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** academic_research · **Prize:** $100,000 · **Teams:** 1,282

The competition focused on classifying dataset references (DOIs and Accession IDs) within academic papers, requiring models to accurately distinguish primary versus secondary citation roles. Winning approaches prioritized high-recall candidate retrieval using external corpora like DataCite, followed by diverse classification strategies ranging from metadata-based models to fine-tuned LLMs. The most critical technical insight was the adoption of hybrid pipelines, combining deterministic regex parsing and strict prompt engineering with quantized LLMs to stabilize performance over complex, end-to-end model training.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [academic_research](../../by_domain/academic_research.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_20](solutions/rank_20/solution.md)

The competition focused on extracting and classifying dataset references (DOIs and Accession IDs) in scientific papers, requiring models to distinguish primary versus secondary citation roles. Winning approaches universally prioritized high-recall candidate retrieval via external corpora like DataCite and Europe PMC, followed by diverse classification strategies ranging from metadata-based CatBoost models and deterministic rules to fine-tuned LLMs and DeBERTa ensembles, all stabilized by techniques such as EMA, multi-seed averaging, and synthetic labeling to overcome noisy data and sparse labels.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_anglolodorf-fork-of-0-606-after-llm-993720](notebooks/votes_01_anglolodorf-fork-of-0-606-after-llm-993720/fork-of-0-606-after-llm-993720.ipynb)
- [votes_02_imdadulhasanhamim-lb-0-62-llm-prediction](notebooks/votes_02_imdadulhasanhamim-lb-0-62-llm-prediction/lb-0-62-llm-prediction.ipynb)
- [votes_03_kawchar85-lb-0-548-fork-of-fork-of-fork-of-fork-of](notebooks/votes_03_kawchar85-lb-0-548-fork-of-fork-of-fork-of-fork-of/lb-0-548-fork-of-fork-of-fork-of-fork-of.ipynb)
- [votes_04_aerdem4-mdc-search-llm-logits-processor-zoo](notebooks/votes_04_aerdem4-mdc-search-llm-logits-processor-zoo/mdc-search-llm-logits-processor-zoo.ipynb)
- [votes_05_mccocoful-notebook2d0b45c244](notebooks/votes_05_mccocoful-notebook2d0b45c244/notebook2d0b45c244.ipynb)
- [votes_06_kawchar85-lb-0-289-improved-basline-prompt-engineering](notebooks/votes_06_kawchar85-lb-0-289-improved-basline-prompt-engineering/lb-0-289-improved-basline-prompt-engineering.ipynb)
- [votes_07_verracodeguacas-semantically-aware-mention-classification-stack](notebooks/votes_07_verracodeguacas-semantically-aware-mention-classification-stack/semantically-aware-mention-classification-stack.ipynb)
- [votes_08_yeoyunsianggeremie-keyword-search-llm-baseline-cv-0-120-lb-0-105](notebooks/votes_08_yeoyunsianggeremie-keyword-search-llm-baseline-cv-0-120-lb-0-105/keyword-search-llm-baseline-cv-0-120-lb-0-105.ipynb)
- [votes_09_yusuketogashi-lb-0-598-mdc-fork-of-solution-ed608a](notebooks/votes_09_yusuketogashi-lb-0-598-mdc-fork-of-solution-ed608a/lb-0-598-mdc-fork-of-solution-ed608a.ipynb)
- [votes_10_kurisew-fdr25-llm-baseline](notebooks/votes_10_kurisew-fdr25-llm-baseline/fdr25-llm-baseline.ipynb)

The community's top-voted notebooks predominantly implement hybrid regex-LLM pipelines to extract and classify dataset citations from scientific PDFs. They rely heavily on quantized Qwen2.5/32B models via vLLM, constrained decoding, and context windows to distinguish primary/secondary data from literature references. The consensus emphasizes deterministic text parsing, strict prompt engineering, and heuristic post-filtering over traditional model training or complex architectures.
