# Stable Diffusion - Image to Prompts (2023)

**Modality:** multimodal · **Task:** generation · **Metric:** other · **Domain:** multimodal_generation · **Prize:** $50,000 · **Teams:** 1,231

The competition required predicting accurate text prompts from generated images, utilizing a multimodal generation task evaluated by MeanCosineSimilarity. Winning solutions involved massive synthetic data generation, iterative dataset curation, and fine-tuning large vision-language models like CLIP and BLIP-2. The most critical insight was the effective combination of generative captioning with discriminative embedding extraction, often optimized through ensemble methods and strategic data filtering.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [generation](../../by_task/generation.md) · [other](../../by_metric/other.md) · [multimodal_generation](../../by_domain/multimodal_generation.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [diffusion](../../by_model_family/diffusion.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_xx_386819](solutions/rank_xx_386819/solution.md)
- [rank_xx_398529](solutions/rank_xx_398529/solution.md)

This competition focused on image-to-prompt prediction, requiring models to accurately reconstruct or predict text descriptions from generated images. Winning approaches heavily relied on massive synthetic data generation via Stable Diffusion, iterative dataset curation, and fine-tuning large vision-language models (primarily CLIP and BLIP-2 variants). Success was driven by strategic data filtering, architectural tweaks for high-resolution inputs, and carefully weighted ensembles of diverse model embeddings.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_leonidkulyk-lb-0-45836-blip-clip-clip-interrogator](notebooks/votes_01_leonidkulyk-lb-0-45836-blip-clip-clip-interrogator/lb-0-45836-blip-clip-clip-interrogator.ipynb)
- [votes_02_inversion-calculating-stable-diffusion-prompt-embeddings](notebooks/votes_02_inversion-calculating-stable-diffusion-prompt-embeddings/calculating-stable-diffusion-prompt-embeddings.ipynb)
- [votes_03_burhanuddinlatsaheb-text-to-image-generation-stable-diffusion](notebooks/votes_03_burhanuddinlatsaheb-text-to-image-generation-stable-diffusion/text-to-image-generation-stable-diffusion.ipynb)
- [votes_04_lhllmlt-sdip-clip-knnregression-clip-vit](notebooks/votes_04_lhllmlt-sdip-clip-knnregression-clip-vit/sdip-clip-knnregression-clip-vit.ipynb)
- [votes_05_motono0223-clipinterrogator-ofa-vit](notebooks/votes_05_motono0223-clipinterrogator-ofa-vit/clipinterrogator-ofa-vit.ipynb)
- [votes_06_finlay-stable-diffusion-vit-baseline-inference-with-tta](notebooks/votes_06_finlay-stable-diffusion-vit-baseline-inference-with-tta/stable-diffusion-vit-baseline-inference-with-tta.ipynb)
- [votes_07_maverickss26-lb-0-55161-clipinterrogator-ofa-vit](notebooks/votes_07_maverickss26-lb-0-55161-clipinterrogator-ofa-vit/lb-0-55161-clipinterrogator-ofa-vit.ipynb)
- [votes_08_danpresil1-segment-anything-model-sam-prompt-examples](notebooks/votes_08_danpresil1-segment-anything-model-sam-prompt-examples/segment-anything-model-sam-prompt-examples.ipynb)
- [votes_09_leonidkulyk-lb-0-42118-laion-s-coca-vit-openclip](notebooks/votes_09_leonidkulyk-lb-0-42118-laion-s-coca-vit-openclip/lb-0-42118-laion-s-coca-vit-openclip.ipynb)
- [votes_10_motono0223-cv-0-56624-lb-0-4937-clip-interrogator-ofa](notebooks/votes_10_motono0223-cv-0-56624-lb-0-4937-clip-interrogator-ofa/cv-0-56624-lb-0-4937-clip-interrogator-ofa.ipynb)

The community's top-voted notebooks primarily focus on zero-shot and ensemble inference pipelines for prompt generation, leveraging pre-trained vision-language models like CLIP Interrogator, OFA, and ViT architectures. Authors emphasize lightweight optimization tricks such as cosine similarity substitution, test-time augmentation, and strategic label filtering to boost leaderboard scores without extensive training. The collective work demonstrates how combining generative captioning with discriminative embedding extraction, alongside careful normalization and reference-based k-NN regression, forms a highly effective baseline for diffusion-related tasks.
