#  Yale/UNC-CH - Geophysical Waveform Inversion (2025)

**Modality:** image · **Task:** regression · **Metric:** mae · **Domain:** geophysics · **Prize:** $50,000 · **Teams:** 1,365

This competition required predicting subsurface seismic velocity models from waveforms, framed as an image-to-image regression task. Winning solutions utilized physics-grounded synthetic data generation and advanced architectures like Vision Transformers and hybrid Convformer models. The most critical insight was bridging the gap between computer vision and physical laws through massive synthetic augmentation and iterative pseudo-labeling techniques.

---

**Tags:** [image](../../by_modality/image.md) · [regression](../../by_task/regression.md) · [mae](../../by_metric/mae.md) · [geophysics](../../by_domain/geophysics.md) · [2025](../../by_year/2025.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_xx_578305](solutions/rank_xx_578305/solution.md)
- [rank_xx_579841](solutions/rank_xx_579841/solution.md)
- [rank_xx_582785](solutions/rank_xx_582785/solution.md)

This competition focused on seismic velocity inversion, framing the task as an image-to-image regression problem where models must predict subsurface velocity models from seismic waveforms. Winning approaches heavily leveraged physics-grounded synthetic data generation, architectural shifts toward Vision Transformers and hybrid Convformer/CAFormer models, and advanced refinement techniques like regularized Full Waveform Inversion (FWI) and differentiable simulator optimization. Success consistently depended on bridging the CV-LB gap through massive synthetic augmentation, iterative pseudo-labeling, and family-specific post-processing or checkpoint ensembling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_brendanartley-convnext-full-resolution-baseline](notebooks/votes_01_brendanartley-convnext-full-resolution-baseline/convnext-full-resolution-baseline.ipynb)
- [votes_02_hanchenwang114-waveform-inversion-kaggle-competition-tutorial](notebooks/votes_02_hanchenwang114-waveform-inversion-kaggle-competition-tutorial/waveform-inversion-kaggle-competition-tutorial.ipynb)
- [votes_03_brendanartley-caformer-full-resolution-improved](notebooks/votes_03_brendanartley-caformer-full-resolution-improved/caformer-full-resolution-improved.ipynb)
- [votes_04_overvalueawareness-caformer-full-resolution-improved](notebooks/votes_04_overvalueawareness-caformer-full-resolution-improved/caformer-full-resolution-improved.ipynb)
- [votes_05_brendanartley-hgnet-v2-starter](notebooks/votes_05_brendanartley-hgnet-v2-starter/hgnet-v2-starter.ipynb)
- [votes_06_atom1231-ensemble-csv-for-more-files](notebooks/votes_06_atom1231-ensemble-csv-for-more-files/ensemble-csv-for-more-files.ipynb)
- [votes_07_egortrushin-gwi-unet-with-float16-dataset](notebooks/votes_07_egortrushin-gwi-unet-with-float16-dataset/gwi-unet-with-float16-dataset.ipynb)
- [votes_08_egortrushin-gwi-improved-unet-pipepline-with-larger-dataset](notebooks/votes_08_egortrushin-gwi-improved-unet-pipepline-with-larger-dataset/gwi-improved-unet-pipepline-with-larger-dataset.ipynb)
- [votes_09_bguberfain-dumbnet](notebooks/votes_09_bguberfain-dumbnet/dumbnet.ipynb)
- [votes_10_adhok93-5-depth-u-net-with-residual](notebooks/votes_10_adhok93-5-depth-u-net-with-residual/5-depth-u-net-with-residual.ipynb)

The community's top-voted notebooks focus on full-resolution seismic waveform inversion, heavily favoring U-Net and vision backbone architectures (ConvNeXt, CAFormer, HGNet-V2) paired with custom decoders. Practitioners prioritize memory-efficient data pipelines (mmap, float16 conversion, WebDataset sharding), training stability tricks (InstanceNorm, EMA, AMP), and robust inference strategies (TTA, multi-checkpoint ensembling). A notable subset also addresses infrastructure challenges, providing utilities for large-scale CSV ensembling and distributed GPU training.
