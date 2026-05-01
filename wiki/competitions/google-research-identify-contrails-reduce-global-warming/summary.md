# Google Research - Identify Contrails to Reduce Global Warming (2023)

**Modality:** image · **Task:** segmentation · **Metric:** other · **Domain:** weather_and_climate · **Prize:** $50,000 · **Teams:** 954

This competition required high-precision semantic segmentation of contrails from satellite imagery. Winning solutions utilized U-Net architectures combined with powerful vision transformers or CNN backbones. The most critical technical insight was addressing a systematic half-pixel misalignment between the ground truth masks and input images through careful spatial alignment or shifted augmentations.

---

**Tags:** [image](../../by_modality/image.md) · [segmentation](../../by_task/segmentation.md) · [other](../../by_metric/other.md) · [weather_and_climate](../../by_domain/weather_and_climate.md) · [2023](../../by_year/2023.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)

This contrail detection competition centered on high-precision satellite image segmentation, where winning approaches heavily relied on U-Net architectures paired with strong vision transformers or CNN backbones. A defining challenge was a systematic half-pixel misalignment between ground truth masks and input images, which required careful spatial alignment, symmetrized targets, or shifted augmentations to prevent performance degradation. Successful pipelines combined temporal context via 2.5D stacking or low-resolution feature mixing, leveraged soft/averaged labels to mitigate annotation noise, and secured final scores through carefully weighted ensembling, percentile thresholding, and extensive test-time augmentation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_inversion-visualizing-contrails](notebooks/votes_01_inversion-visualizing-contrails/visualizing-contrails.ipynb)
- [votes_02_egortrushin-gr-icrgw-training-with-4-folds](notebooks/votes_02_egortrushin-gr-icrgw-training-with-4-folds/gr-icrgw-training-with-4-folds.ipynb)
- [votes_03_utm529fg-gr-icrgw-pl-pipeline-improved-0-649](notebooks/votes_03_utm529fg-gr-icrgw-pl-pipeline-improved-0-649/gr-icrgw-pl-pipeline-improved-0-649.ipynb)
- [votes_04_inversion-contrails-rle-submission](notebooks/votes_04_inversion-contrails-rle-submission/contrails-rle-submission.ipynb)
- [votes_05_joebeachcapital-lb-0-653-pl-pipeline-improved-gr-icrgw](notebooks/votes_05_joebeachcapital-lb-0-653-pl-pipeline-improved-gr-icrgw/lb-0-653-pl-pipeline-improved-gr-icrgw.ipynb)
- [votes_06_mnokno-getting-started-eda-model-train-submit](notebooks/votes_06_mnokno-getting-started-eda-model-train-submit/getting-started-eda-model-train-submit.ipynb)
- [votes_07_shashwatraman-simple-unet-pytorch-baseline-infer](notebooks/votes_07_shashwatraman-simple-unet-pytorch-baseline-infer/simple-unet-pytorch-baseline-infer.ipynb)
- [votes_08_shashwatraman-simple-unet-pytorch-baseline-train](notebooks/votes_08_shashwatraman-simple-unet-pytorch-baseline-train/simple-unet-pytorch-baseline-train.ipynb)
- [votes_09_egortrushin-gr-icrgw-pytorch-lightning-baseline-unet-resnest](notebooks/votes_09_egortrushin-gr-icrgw-pytorch-lightning-baseline-unet-resnest/gr-icrgw-pytorch-lightning-baseline-unet-resnest.ipynb)
- [votes_10_royalacecat-pesudo-shake-shake-up](notebooks/votes_10_royalacecat-pesudo-shake-shake-up/pesudo-shake-shake-up.ipynb)

The community's top-voted notebooks primarily focus on establishing robust semantic segmentation baselines for satellite contrail detection, heavily utilizing UNet architectures with ResNeSt or EfficientNet encoders. They emphasize practical workflow optimizations such as mixed-precision training, PyTorch Lightning structuring, and false-color band compositing to enhance feature visibility. Additionally, several notebooks address critical competition-specific challenges like severe pixel-level class imbalance, RLE submission formatting, and threshold optimization.
