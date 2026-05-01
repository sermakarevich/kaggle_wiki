# RSNA STR Pulmonary Embolism Detection (2020)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $30,000 · **Teams:** 784

The competition required predicting pulmonary embolism presence at both the image and study level using massive 3D CT datasets. Winning solutions employed multi-stage pipelines, extracting features via 2D or 3D CNNs and aggregating these embeddings using sequence models like LSTMs or Transformers. The most critical technical insight involves enforcing label consistency and integrating physical constraints or metadata to bridge image-level predictions to accurate study-level scoring.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_23](solutions/rank_23/solution.md)

The RSNA Pulmonary Embolism Detection competition required predicting image-level and study-level PE presence from massive 3D CT scan datasets. Winning approaches consistently adopted multi-stage pipelines that first extract 2D or 3D CNN features from windowed DICOM slices, then aggregate these embeddings using sequence models (GRUs, LSTMs, or Transformers) or stacked classifiers to produce study-level predictions. Success heavily relied on handling severe class imbalance, enforcing label consistency post-prediction, and strategically curating training data (e.g., focusing on positive exams or specific anatomical windows).

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_allunia-pulmonary-dicom-preprocessing](notebooks/votes_01_allunia-pulmonary-dicom-preprocessing/pulmonary-dicom-preprocessing.ipynb)
- [votes_02_khyeh0719-cnn-gru-baseline-stage2-train-inference](notebooks/votes_02_khyeh0719-cnn-gru-baseline-stage2-train-inference/cnn-gru-baseline-stage2-train-inference.ipynb)
- [votes_03_boliu0-monai-3d-cnn-inference](notebooks/votes_03_boliu0-monai-3d-cnn-inference/monai-3d-cnn-inference.ipynb)
- [votes_04_seraphwedd18-pe-detection-with-keras-model-creation](notebooks/votes_04_seraphwedd18-pe-detection-with-keras-model-creation/pe-detection-with-keras-model-creation.ipynb)
- [votes_05_boliu0-monai-3d-cnn-training](notebooks/votes_05_boliu0-monai-3d-cnn-training/monai-3d-cnn-training.ipynb)
- [votes_06_osciiart-baseline-with-no-image](notebooks/votes_06_osciiart-baseline-with-no-image/baseline-with-no-image.ipynb)
- [votes_07_paulorzp-mean-baseline](notebooks/votes_07_paulorzp-mean-baseline/mean-baseline.ipynb)
- [votes_08_nitindatta-pulmonary-embolism-dicom-preprocessing-eda](notebooks/votes_08_nitindatta-pulmonary-embolism-dicom-preprocessing-eda/pulmonary-embolism-dicom-preprocessing-eda.ipynb)
- [votes_09_wrrosa-advanced-dicom-ct-3d-visualizations-with-vtk](notebooks/votes_09_wrrosa-advanced-dicom-ct-3d-visualizations-with-vtk/advanced-dicom-ct-3d-visualizations-with-vtk.ipynb)
- [votes_10_bryanb-vinbigdata-chest-x-ray-eda-fusing-boxes](notebooks/votes_10_bryanb-vinbigdata-chest-x-ray-eda-fusing-boxes/vinbigdata-chest-x-ray-eda-fusing-boxes.ipynb)

The community's top-voted notebooks focus heavily on DICOM preprocessing, metadata-driven baselines, and hybrid CNN-RNN or 3D CNN architectures for pulmonary embolism detection. They emphasize critical physical dimension normalization, multi-window CT channeling, and position-aware aggregation strategies to align image-level predictions with exam-level scoring rules. Additionally, several notebooks highlight robust EDA techniques, VTK-based 3D visualization, and efficient handling of limited medical imaging datasets through aggressive augmentation and transfer learning.
