# Quick, Draw! Doodle Recognition Challenge (2018)

**Modality:** image · **Task:** classification · **Metric:** map · **Domain:** doodle_recognition · **Prize:** $25,000 · **Teams:** 1,309

This competition required classifying hand-drawn doodles from raw, variable-length stroke data, necessitating models capable of handling temporal sequences and multi-class distributions. Winning solutions utilized large ensembles combining CNNs and RNNs, often by transforming raw stroke vectors into multi-channel raster images or grids. The most critical technical insight was that maximizing performance relied heavily on sophisticated post-processing techniques, such as checkpoint averaging and correlation-aware weighting.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [doodle_recognition](../../by_domain/doodle_recognition.md) · [2018](../../by_year/2018.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_24](solutions/rank_24/solution.md)

This competition focused on recognizing hand-drawn doodles from raw stroke data, requiring robust handling of variable-length sequences, temporal information, and multi-class distributions. Winning approaches predominantly leveraged large ensembles of pre-trained CNNs and RNNs, often converting raw strokes into multi-channel images or grids, and relied heavily on sophisticated post-processing, checkpoint averaging, and correlation-aware weighting to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gaborfodor-greyscale-mobilenet-lb-0-892](notebooks/votes_01_gaborfodor-greyscale-mobilenet-lb-0-892/greyscale-mobilenet-lb-0-892.ipynb)
- [votes_02_kmader-quickdraw-baseline-lstm-reading-and-submission](notebooks/votes_02_kmader-quickdraw-baseline-lstm-reading-and-submission/quickdraw-baseline-lstm-reading-and-submission.ipynb)
- [votes_03_jpmiller-image-based-cnn](notebooks/votes_03_jpmiller-image-based-cnn/image-based-cnn.ipynb)
- [votes_04_gaborfodor-shuffle-csvs](notebooks/votes_04_gaborfodor-shuffle-csvs/shuffle-csvs.ipynb)
- [votes_05_inversion-getting-started-viewing-quick-draw-doodles-etc](notebooks/votes_05_inversion-getting-started-viewing-quick-draw-doodles-etc/getting-started-viewing-quick-draw-doodles-etc.ipynb)
- [votes_06_jsylas-mobilenet-lb-0-900-forked-from-beluga](notebooks/votes_06_jsylas-mobilenet-lb-0-900-forked-from-beluga/mobilenet-lb-0-900-forked-from-beluga.ipynb)
- [votes_08_gaborfodor-how-to-draw-an-owl-lb-0-002](notebooks/votes_08_gaborfodor-how-to-draw-an-owl-lb-0-002/how-to-draw-an-owl-lb-0-002.ipynb)
- [votes_09_leighplt-pytorch-starter-kit](notebooks/votes_09_leighplt-pytorch-starter-kit/pytorch-starter-kit.ipynb)
- [votes_10_huyenvyvy-fork-of-combining-cnn-and-rnn](notebooks/votes_10_huyenvyvy-fork-of-combining-cnn-and-rnn/fork-of-combining-cnn-and-rnn.ipynb)

The community's top-voted notebooks primarily focus on establishing strong baselines and tutorials for converting vector-based stroke data into raster images or sequential tensors for deep learning. They emphasize memory-efficient data handling via chunking and custom generators, alongside the training of lightweight CNNs (MobileNet, ResNet) and RNNs (LSTM) on the QuickDraw dataset. Several notebooks also highlight critical preprocessing quirks, cross-validation utilities, and post-processing ensemble techniques to maximize leaderboard performance.
