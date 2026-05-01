# Google Universal Image Embedding (2022)

**Modality:** image · **Task:** classification · **Metric:** custom · **Domain:** computer_vision · **Prize:** $50,000 · **Teams:** 1,022

This competition required fine-grained image retrieval by generating robust, discriminative embeddings. Winning solutions consistently fine-tuned large vision transformers (ViT-L/H) using ArcFace losses, emphasizing strategic learning rate scheduling and careful patch management. The most critical insight is maximizing the variance within the embedding space through diverse augmentation or weight-averaging to prevent overfitting.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [custom](../../by_metric/custom.md) · [computer_vision](../../by_domain/computer_vision.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)

The competition centered on fine-grained image retrieval, where top solutions converged on fine-tuning large-scale pre-trained vision transformers (ViT-L/H) with ArcFace-based losses. Winning approaches consistently emphasized strategic learning rate stratification, careful resolution/patch management, and diverse augmentation or weight-averaging techniques to maximize embedding space variance without overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_motono0223-guie-clip-tensorflow-train-example](notebooks/votes_01_motono0223-guie-clip-tensorflow-train-example/guie-clip-tensorflow-train-example.ipynb)
- [votes_02_thedevastator-embeddings-brute-force](notebooks/votes_02_thedevastator-embeddings-brute-force/embeddings-brute-force.ipynb)
- [votes_03_motono0223-guie-tensorflow-clip-distancelayer-sub-dim64](notebooks/votes_03_motono0223-guie-tensorflow-clip-distancelayer-sub-dim64/guie-tensorflow-clip-distancelayer-sub-dim64.ipynb)
- [votes_04_thedevastator-weighted-clip-convnext-embeddings](notebooks/votes_04_thedevastator-weighted-clip-convnext-embeddings/weighted-clip-convnext-embeddings.ipynb)
- [votes_05_awsaf49-gcvit-global-context-vision-transformer](notebooks/votes_05_awsaf49-gcvit-global-context-vision-transformer/gcvit-global-context-vision-transformer.ipynb)
- [votes_06_hmendonca-torch-official-clip-timm-embeddings](notebooks/votes_06_hmendonca-torch-official-clip-timm-embeddings/torch-official-clip-timm-embeddings.ipynb)
- [votes_07_hmendonca-drop-pca-for-ensemble-of-embeddings](notebooks/votes_07_hmendonca-drop-pca-for-ensemble-of-embeddings/drop-pca-for-ensemble-of-embeddings.ipynb)
- [votes_08_motono0223-guie-tensorflow-clip-distancelayer-train-dim64](notebooks/votes_08_motono0223-guie-tensorflow-clip-distancelayer-train-dim64/guie-tensorflow-clip-distancelayer-train-dim64.ipynb)
- [votes_09_iglovikov-who-can-improve-the-score](notebooks/votes_09_iglovikov-who-can-improve-the-score/who-can-improve-the-score.ipynb)
- [votes_10_burhanuddinlatsaheb-guie-pytorch-ensembling-vit-convnext-xlarge](notebooks/votes_10_burhanuddinlatsaheb-guie-pytorch-ensembling-vit-convnext-xlarge/guie-pytorch-ensembling-vit-convnext-xlarge.ipynb)

The top-voted notebooks predominantly focus on feature extraction, model ensembling, and efficient deployment pipelines for large-scale vision tasks, with a strong emphasis on foundation models like CLIP and ConvNeXt. Contributors demonstrate diverse strategies ranging from frozen backbone embedding fusion and PCA-based dimensionality reduction to memory-efficient decoupled training and TorchScript serialization. The community prioritizes practical, competition-ready workflows that maximize leaderboard performance through architectural tweaks, statistical blending, and streamlined submission packaging.
