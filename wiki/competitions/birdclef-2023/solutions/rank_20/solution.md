# 20th place solution: SED + CNN ensemble using onnx

- **Author:** moritake04
- **Date:** 2023-05-25T03:31:58.853Z
- **Topic ID:** 412742
- **URL:** https://www.kaggle.com/competitions/birdclef-2023/discussion/412742

**GitHub links found:**
- https://github.com/moritake04/birdclef-2023

---

First, I would like to thank the competition hosts for organizing this competition and also the participants.

I would especially like to express a huge thank you to my teammates @yokuyama, @yiiino, @mobykjr, and @vupasama !!!

## Overview

My final submission is an ensemble of the following 5 models.

- eca_nfnet_l0 (SED)
- eca_nfnet_l0 (Simple CNN)
- tf_efficientnetv2_b0 (SED)
- tf_efficientnet_b0.ns (Simple CNN)
- tf_mobilenetv3_large_100 (Simple CNN)

These models were accelerated using onnx.

## Our Approach

- Model
    - We used two main model structures: a SED and a simple CNN.
    - For the SED model, We created it based on @kaerurururu's notebook from BirdCLEF 2022.
    [https://www.kaggle.com/code/kaerunantoka/birdclef2022-use-2nd-label-f0](https://www.kaggle.com/code/kaerunantoka/birdclef2022-use-2nd-label-f0)
- Audio
    - Torchaudio was used.
    - Waveform
        - duration: 5s
        - sample rate: 32000
        - Secondary label was used (used with soft label at 0.5)
        - If the audio was less than 5 seconds, the audio was repeated and concatenated until it exceeds 5 seconds
        - Used the first 5s of the audio during validation.
        - Normalized with audiomentations.Normalize
    - Mel Spectrogram
        - n_fft: 2048
        - win_length: 2048
        - hop_length: 320
        - f_min: 50
        - f_max: 14000
        - n_mels: 128
        - top_db: 80
        - Standardized using the mean and standard deviation of the ImageNet.
- Model Parameters
    - drop_rate: 0.5
    - drop_path_rate: 0.2
    - criterion: BCEWithLogitsLoss (label smoothing: 0.0025)
    - optimizer: AdamW (lr: 1.0e-3, weight_decay: 1.0e-2)
    - scheduler: OneCycleLR (pct_start: 0.1, div_factor: 1.0e+3, max_lr: 1.0e-3)
    - epoch: 30
    - batch_size: 32
- Data Augmentation
    - waveform
        - During training, we extracted random crops or the first 5s of the audio from the total audio. Each was done at a ratio of 50% each.
        - audiomentations were used.
            - audiomentations.AddBackgroundNoise
            - audiomentations.AddGaussianSNR
            - audiomentations.AddGaussianNoise
        - BackgroundNoise was based on the first-place solution from Birdclef2022. We used this dataset.
            [https://www.kaggle.com/datasets/christofhenkel/birdclef2021-background-noise](https://www.kaggle.com/datasets/christofhenkel/birdclef2021-background-noise)
    - melspectrogram
        - Torchaudio masking was used.
            - torchaudio.transforms.FrequencyMasking(
        freq_mask_param=mel_specgram.shape[1] // 5
        )
            - torchaudio.transforms.TimeMasking(
        time_mask_param=mel_specgram.shape[2] // 5
        )
        - mixup (alpha = 0.5), cutmix (alpha = 0.5)
- Pretraining
    - Data from Birdclef 2021 and 2022 were used for pre-training.
    - Pre-training was done with a duration of 15s and no oversampling.
        - Duration of 15s seemed to be better than 5s for pre-training.
- Dealing with Imbalance Data
    - We oversampled and set up each class to have at least 50 data.
- Adding Nocall Data
    - The nocall data used the background noise audio used in augmentation. The nocall data was created with all labels set to 0.
- post-processing
    - For the SED model, the output was averaged framewise and clipwise.
- Inference Acceleration
    - We used onnx, which was considerably faster than torchscript.
    - Data preprocessing was standardized so that the same preprocessed data could be input into multiple models.
    - Data was preprocessed in advance and stored in a dict. Parallel processing was used for this preprocessing.
- CV Strategy
    - StratifiedKFold (n=5, stratify=primary_label)
    - All bird species were included in the training data.

## What Worked

- oversampling
- Random cropping or extraction of the first 5s of audio from the total audio during training (each executed at a ratio of 50%).
- The following augmentation
    - Background noise, Gaussian noise , Mask melspectrogram
- SED model
- label smoothing
- Adding Nocall Data
- In the pre-training, increase the duration
- Ensemble
    - The SED model and simple CNN ensemble were good.
- secondary label
- Set up many numworkers in the data loader → learning speed is greatly increased!

## What Didn’t Worked

- The following augmentation
    - Pink noise, Random volume
- Focal Loss
- Long durations (15s, 30s, etc.) when training on 2023 data.
- Dealing with previous and next seconds of audio data in the submission
    - Use 5 seconds before and after for a total of 15 seconds to create a mel spectrogram and predict → Notebook Timeout
    - Moving average, moving weighted average
- Large Models
- geometric mean
- LSTM head
- strong dropout
- rank ensemble
- hand labeling
    - It is thought to have led to overfitting…

## Code

- GitHub (My training code) →  https://github.com/moritake04/birdclef-2023