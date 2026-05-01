# AI Mathematical Olympiad - Progress Prize 3 (2025)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** mathematics · **Prize:** $2,207,152 · **Teams:** 4,138

The competition challenged participants to solve complex mathematical problems under strict time constraints, prioritizing inference efficiency over model size. Winning approaches leveraged highly optimized pipelines using quantized LLMs, speculative decoding, and dynamic token budgeting, often integrating code execution and sophisticated ensembling. The most critical technical insight is that maximizing throughput through inference engineering and alignment fine-tuning was as crucial as the underlying model architecture.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [mathematics](../../by_domain/mathematics.md) · [2025](../../by_year/2025.md)
**Models:** [transformer](../../by_model_family/transformer.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_05](solutions/rank_05/solution.md)
- [rank_xx_638787](solutions/rank_xx_638787/solution.md)
- [rank_xx_671835](solutions/rank_xx_671835/solution.md)

The Kaggle AI Mathematical Olympiad Progress Prize 2 challenged participants to solve complex mathematical problems under strict inference time constraints, favoring efficiency and robust orchestration over raw model scale. Winning approaches converged on highly optimized inference pipelines leveraging quantized LLMs, speculative decoding, and dynamic token budgeting, while integrating code execution and custom early-stopping mechanisms to maximize throughput. Final submissions were consistently refined through sophisticated ensembling strategies, including weighted voting, checkpoint merging, and tool-call-aware aggregation, demonstrating that inference engineering and alignment fine-tuning were as critical as model architecture.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_nihilisticneuralnet-44-50-let-me-over-cook](notebooks/votes_01_nihilisticneuralnet-44-50-let-me-over-cook/44-50-let-me-over-cook.ipynb)
- [votes_02_ryanholbrook-aimo-3-submission-demo](notebooks/votes_02_ryanholbrook-aimo-3-submission-demo/aimo-3-submission-demo.ipynb)
- [votes_03_andreasbis-aimo-3-gpt-oss-120b-with-tools](notebooks/votes_03_andreasbis-aimo-3-gpt-oss-120b-with-tools/aimo-3-gpt-oss-120b-with-tools.ipynb)
- [votes_04_amanatar-ans-verifys](notebooks/votes_04_amanatar-ans-verifys/ans-verifys.ipynb)
- [votes_05_zaynyu-40-50-gpt-oss-120b-tir-dynamictime-kernelpool](notebooks/votes_05_zaynyu-40-50-gpt-oss-120b-tir-dynamictime-kernelpool/40-50-gpt-oss-120b-tir-dynamictime-kernelpool.ipynb)
- [votes_06_friederrr-aimo-3-submission-demo-notebook-2-2](notebooks/votes_06_friederrr-aimo-3-submission-demo-notebook-2-2/aimo-3-submission-demo-notebook-2-2.ipynb)
- [votes_07_nihilisticneuralnet-43-50-aimo-3-gpt-oss-120b-weighted-entropy](notebooks/votes_07_nihilisticneuralnet-43-50-aimo-3-gpt-oss-120b-weighted-entropy/43-50-aimo-3-gpt-oss-120b-weighted-entropy.ipynb)
- [votes_08_nihilisticneuralnet-aimo3-streaming-inference-reflexion-prompting](notebooks/votes_08_nihilisticneuralnet-aimo3-streaming-inference-reflexion-prompting/aimo3-streaming-inference-reflexion-prompting.ipynb)
- [votes_09_shelterw-15-15-aime-2026-i-120b-in-20mins](notebooks/votes_09_shelterw-15-15-aime-2026-i-120b-in-20mins/15-15-aime-2026-i-120b-in-20mins.ipynb)
- [votes_10_shreyansh01m-41-50-same-as-parthenos-s-no-modifications](notebooks/votes_10_shreyansh01m-41-50-same-as-parthenos-s-no-modifications/41-50-same-as-parthenos-s-no-modifications.ipynb)

The community's top-voted notebooks for this mathematical Olympiad competition focus almost exclusively on high-throughput LLM inference pipelines and tool-augmented reasoning rather than traditional EDA or feature engineering. Baselines are minimal, with the primary architectural focus on serving open-weight models like gpt-oss-120b and Qwen3-32B-FP8 via vLLM under strict GPU constraints. Performance gains are driven by dynamic time budgeting, parallel multi-attempt generation, and sophisticated entropy-weighted or log-weighted voting strategies for answer aggregation.
