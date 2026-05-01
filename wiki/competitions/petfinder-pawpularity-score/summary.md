# PetFinder.my - Pawpularity Contest (2021)

**Modality:** image · **Task:** regression · **Metric:** rmse · **Domain:** animal_shelter · **Prize:** $25,000 · **Teams:** 3,537

The PetFinder.my contest required predicting pet adoption popularity using images, a regression task evaluated by RMSE. Winning solutions combined advanced vision models, such as Vision Transformers and CNNs, with traditional regression techniques by fusing image embeddings with structured metadata. The most critical insight was the necessity of diverse, multi-head ensembling and rigorous cross-validation to stabilize predictions and maximize leaderboard performance.

---

**Tags:** [image](../../by_modality/image.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [animal_shelter](../../by_domain/animal_shelter.md) · [2021](../../by_year/2021.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_18](solutions/rank_18/solution.md)

The Petfinder.my Pawpularity contest focused on predicting pet adoption popularity from images, with top solutions relying heavily on large-scale vision model ensembles and advanced feature extraction techniques. Winning approaches predominantly combined pretrained CNNs and Vision Transformers with tabular regression models (like SVR or GBDT), leveraging cross-competition metadata transfer, rigorous cross-validation corrections, and diversity-driven ensembling strategies to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_phalanx-train-swin-t-pytorch-lightning](notebooks/votes_01_phalanx-train-swin-t-pytorch-lightning/train-swin-t-pytorch-lightning.ipynb)
- [votes_02_cdeotte-rapids-svr-boost-17-8](notebooks/votes_02_cdeotte-rapids-svr-boost-17-8/rapids-svr-boost-17-8.ipynb)
- [votes_03_warotjanpinitrat-lovely-doggo-with-bonky-fastai-timm](notebooks/votes_03_warotjanpinitrat-lovely-doggo-with-bonky-fastai-timm/lovely-doggo-with-bonky-fastai-timm.ipynb)
- [votes_04_abhishek-tez-pawpular-swin-ference](notebooks/votes_04_abhishek-tez-pawpular-swin-ference/tez-pawpular-swin-ference.ipynb)
- [votes_05_tanlikesmath-petfinder-pawpularity-eda-fastai-starter](notebooks/votes_05_tanlikesmath-petfinder-pawpularity-eda-fastai-starter/petfinder-pawpularity-eda-fastai-starter.ipynb)
- [votes_06_stefanojp-clean-petfinder-fastai-kf-10-mixup-the-best](notebooks/votes_06_stefanojp-clean-petfinder-fastai-kf-10-mixup-the-best/clean-petfinder-fastai-kf-10-mixup-the-best.ipynb)
- [votes_07_bobber-petfinder-fastai-with-dataaugmentation-kfold-10](notebooks/votes_07_bobber-petfinder-fastai-with-dataaugmentation-kfold-10/petfinder-fastai-with-dataaugmentation-kfold-10.ipynb)
- [votes_08_abhishek-tez-pawpular-training](notebooks/votes_08_abhishek-tez-pawpular-training/tez-pawpular-training.ipynb)
- [votes_09_debarshichanda-pytorch-hybrid-swin-transformer-cnn](notebooks/votes_09_debarshichanda-pytorch-hybrid-swin-transformer-cnn/pytorch-hybrid-swin-transformer-cnn.ipynb)
- [votes_10_alexteboul-tutorial-part-1-eda-for-beginners](notebooks/votes_10_alexteboul-tutorial-part-1-eda-for-beginners/tutorial-part-1-eda-for-beginners.ipynb)

The community's top-voted notebooks span beginner-friendly EDA, robust baseline pipelines, and advanced ensemble strategies, heavily focusing on adapting vision transformers like Swin and EfficientNet for regression tasks. Authors consistently demonstrate techniques for handling continuous targets through normalization and binning, while exploring hybrid architectures that fuse CNN embeddings with tabular metadata. The collection emphasizes practical implementation details, including stratified cross-validation, test-time augmentation, and multi-head ensembling to maximize leaderboard performance.
