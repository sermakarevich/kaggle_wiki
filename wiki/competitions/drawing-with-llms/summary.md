# Drawing with LLMs (2025)

**Modality:** text · **Task:** generation · **Metric:** other · **Domain:** text_to_image_generation · **Prize:** $50,000 · **Teams:** 1,309

The competition required generating high-fidelity Scalable Vector Graphics (SVGs) from text prompts while optimizing a harmonic score based on aesthetic quality and VQA fidelity under strict size constraints. Winning solutions utilized hybrid pipelines combining diffusion models with heuristic or differentiable SVG conversion, often incorporating OCR manipulation to maximize the proxy scoring mechanism. The most critical insight was that success hinged not on pure generation quality, but on adaptive candidate selection and precise post-processing compression to balance visual fidelity against strict byte budgets.

---

**Tags:** [text](../../by_modality/text.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [text_to_image_generation](../../by_domain/text_to_image_generation.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [diffusion](../../by_model_family/diffusion.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_19](solutions/rank_19/solution.md)

This competition challenged participants to generate Scalable Vector Graphics (SVGs) from text prompts while strictly adhering to size constraints and maximizing a harmonic score of aesthetic quality and VQA fidelity. Winning approaches converged on hybrid pipelines that combine diffusion-based image generation, heuristic or differentiable SVG conversion, and clever OCR manipulation tricks to game the evaluation pipeline. Success heavily relied on proxy scoring, adaptive candidate selection, and precise compression techniques to balance visual fidelity with strict byte budgets.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-drawing-with-llms-getting-started-with-gemma-2](notebooks/votes_01_ryanholbrook-drawing-with-llms-getting-started-with-gemma-2/drawing-with-llms-getting-started-with-gemma-2.ipynb)
- [votes_02_dster-drawing-with-llms-starter-notebook](notebooks/votes_02_dster-drawing-with-llms-starter-notebook/drawing-with-llms-starter-notebook.ipynb)
- [votes_03_taikimori-old-metric-lb-0-694-sd-boost-via-my-default-svg](notebooks/votes_03_taikimori-old-metric-lb-0-694-sd-boost-via-my-default-svg/old-metric-lb-0-694-sd-boost-via-my-default-svg.ipynb)
- [votes_04_richolson-stable-diffusion-svg-scoring-metric](notebooks/votes_04_richolson-stable-diffusion-svg-scoring-metric/stable-diffusion-svg-scoring-metric.ipynb)
- [votes_05_jiazhuang-new-metric-simple-sd-svg-cv-0-485](notebooks/votes_05_jiazhuang-new-metric-simple-sd-svg-cv-0-485/new-metric-simple-sd-svg-cv-0-485.ipynb)
- [votes_06_jiazhuang-getting-started-qwen2-5-32b-instruct-awq-infer](notebooks/votes_06_jiazhuang-getting-started-qwen2-5-32b-instruct-awq-infer/getting-started-qwen2-5-32b-instruct-awq-infer.ipynb)
- [votes_07_tononnh-ensemble-approach-stable-diffusion-default-svg](notebooks/votes_07_tononnh-ensemble-approach-stable-diffusion-default-svg/ensemble-approach-stable-diffusion-default-svg.ipynb)
- [votes_08_kaiyoo88-new-metric-lb-0-632-sd-svg-ocr-decoy-vqascore](notebooks/votes_08_kaiyoo88-new-metric-lb-0-632-sd-svg-ocr-decoy-vqascore/new-metric-lb-0-632-sd-svg-ocr-decoy-vqascore.ipynb)
- [votes_09_tatamikenn-text-rendering-ocr-exploit-lb-0-305](notebooks/votes_09_tatamikenn-text-rendering-ocr-exploit-lb-0-305/text-rendering-ocr-exploit-lb-0-305.ipynb)
- [votes_10_jiazhuang-new-metric-simple-sd-svg-iterative-optimize](notebooks/votes_10_jiazhuang-new-metric-simple-sd-svg-iterative-optimize/new-metric-simple-sd-svg-iterative-optimize.ipynb)

The top-voted notebooks for the Drawing with LLMs competition primarily focus on inference pipelines and educational tutorials rather than traditional EDA or model training. The community explores two dominant architectural paradigms: direct LLM-based SVG generation (using quantized models like Gemma 2 and Qwen2.5 with strict constraint enforcement) and diffusion-based workflows (leveraging Stable Diffusion combined with custom raster-to-vector conversion and contour extraction). Additionally, several notebooks highlight metric exploitation techniques, Kaggle Package structuring, and iterative post-processing to maximize leaderboard scores within strict file size and time constraints.
