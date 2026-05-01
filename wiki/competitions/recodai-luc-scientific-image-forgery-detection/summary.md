# Recod.ai/LUC - Scientific Image Forgery Detection (2025)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** biomedical_research · **Prize:** $55,000 · **Teams:** 1,564

The competition required detecting copy-move forgery in scientific images, focusing on robust segmentation despite distortions. Winning solutions prioritized traditional signal processing, utilizing techniques like the Discrete Cosine Transform and block-based feature extraction over deep learning. The critical insight is the combination of signal processing for feature extraction with precise spatial matching and advanced post-processing to maximize segmentation accuracy.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [biomedical_research](../../by_domain/biomedical_research.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_613066](solutions/rank_xx_613066/solution.md)

This competition focused on copy-move forgery detection (CMFD), requiring robust methods to identify duplicated regions within images despite various post-processing distortions. Winning approaches heavily relied on traditional signal processing and geometric matching techniques rather than deep learning, specifically leveraging the Discrete Cosine Transform (DCT) and efficient nearest-neighbor search. The successful pipeline emphasized block-based feature extraction, sign-based coefficient analysis for noise resilience, and precise spatial matching to localize forged regions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ravaghi-scientific-image-forgery-detection-dinov2](notebooks/votes_01_ravaghi-scientific-image-forgery-detection-dinov2/scientific-image-forgery-detection-dinov2.ipynb)
- [votes_02_pankajiitr-scientific-forensics-dinov2-cnn-ipynb](notebooks/votes_02_pankajiitr-scientific-forensics-dinov2-cnn-ipynb/scientific-forensics-dinov2-cnn-ipynb.ipynb)
- [votes_03_djamilabenchikh-dinov2-base-multi-task-forgery-detection](notebooks/votes_03_djamilabenchikh-dinov2-base-multi-task-forgery-detection/dinov2-base-multi-task-forgery-detection.ipynb)
- [votes_04_antonoof-eda-r-cnn-model](notebooks/votes_04_antonoof-eda-r-cnn-model/eda-r-cnn-model.ipynb)
- [votes_05_pankajiitr-cnn-dinov2-progressivebilineardecoder](notebooks/votes_05_pankajiitr-cnn-dinov2-progressivebilineardecoder/cnn-dinov2-progressivebilineardecoder.ipynb)
- [votes_06_antonoof-rle-metric-simple-submission](notebooks/votes_06_antonoof-rle-metric-simple-submission/rle-metric-simple-submission.ipynb)
- [votes_07_maheenriaz1122-cnn-dinov2-hybrid-c0bb37](notebooks/votes_07_maheenriaz1122-cnn-dinov2-hybrid-c0bb37/cnn-dinov2-hybrid-c0bb37.ipynb)
- [votes_08_djamilabenchikh-cnn-dinov2-hybrid](notebooks/votes_08_djamilabenchikh-cnn-dinov2-hybrid/cnn-dinov2-hybrid.ipynb)
- [votes_09_abhishekgodara-image-detection-cnn-score-0-324](notebooks/votes_09_abhishekgodara-image-detection-cnn-score-0-324/image-detection-cnn-score-0-324.ipynb)
- [votes_10_hossam82-scientific-image-detection-cnn-0-325](notebooks/votes_10_hossam82-scientific-image-detection-cnn-0-325/scientific-image-detection-cnn-0-325.ipynb)

The community's top-voted notebooks predominantly focus on inference pipelines and lightweight training strategies for scientific image forgery detection, heavily favoring hybrid architectures that pair frozen DINOv2 vision transformers with custom CNN decoders. Contributors emphasize robust post-processing techniques—such as gradient-enhanced adaptive thresholding, morphological refinement, and confidence-based filtering—to suppress false positives on authentic images. Additionally, several notebooks explore foundational baselines, multi-task setups, and forensic feature integration like Error Level Analysis (ELA) to maximize segmentation precision and submission reliability.
