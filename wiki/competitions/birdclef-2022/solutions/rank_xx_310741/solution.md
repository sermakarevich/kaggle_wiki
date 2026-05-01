# Recap of the Top Solutions from the Previous Competition (BirdCLEF 2021)

- **Author:** Sinan Calisir
- **Date:** 2022-03-02T19:41:37.353Z
- **Topic ID:** 310741
- **URL:** https://www.kaggle.com/competitions/birdclef-2022/discussion/310741

**GitHub links found:**
- https://github.com/tattaka/birdclef-2021
- https://github.com/jfpuget/STFT_Transformer

---

- [1st Place Solution (Quick)](https://www.kaggle.com/c/birdclef-2021/discussion/243304) [1st Place Solution (Detailed)](https://www.kaggle.com/c/birdclef-2021/discussion/243927) 
    - First stage: used freefield1010 to classify whether it is a nocall or not from the melspectrogram.
    - Second stage: used short audio to predict which bird is singing. The short audio has noisy labels, so used the results of the 1st stage to weight the labels.
    - Third stage: extracted 5 candidates from the results of the 2nd stage, and together with the information from meta data, trained lightgbm to predict whether the bird would be included in the answer. Only short audio was used for training, and train sound scapes were used for validation.

- [ 2nd Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243463)
    - An ensemble of several CNNs, which take a mel spectrogram representation of a 30 sec wav-crop as input. 
    - Used mixup and added background noise as an augmentation method to improve generalization of the models. 
    - For inference, predict on 5 sec snippets and refine the result by a binary bird/nobird classifier and postprocessing to account for metadata.

- [ 3rd Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/245708)

    - The final solution was an ensembling of 18 checkpoints trained on different CNNS and fold. 
    - During training each models are trained on a clip of 20 seconds. 
    - A post processing is also applied durgin inference based on the prediction at the "clip level" (20 seconds) and the "segment level" (5 seconds)

- [ 4th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243293)

    - Using SED like models with various backbones and the seconds (max 30s, min 10s). 
    - The checkpoint with the smallest oof loss was selected for validation using the same number of seconds as for training.
    - Larger models are trained with shorter segments, such as 10s. Therefore, the labels become noisy. To solve this, only the Attention module was trained with 30s segments on 10 additional epochs.
    - https://github.com/tattaka/birdclef-2021

- [ 5th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243351)

    - Ensemble of 14 models (sed_resnet50, sed_resnest50, sed _efficientnet-b0)
    - Used log-melspectrograms (n_fft = 1536, sr = 21952, hop_length = 245, n_mels = 224, len_chack 448, image_size = 224 * 448, 5 seconds)
    - Add a different sound without birds(rain, noise, conversations, etc.). Added white, pink, and band noise. Slightly accelerated / slowed down recording. Raised the image to a power of 0.5 to 3. at 0.5
    - If there was a bird in the segment, increased the probability of finding it in the entire file.

- [ 6th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/244270)
    - Used the SED model with DenseNet backbone.
    - The logmelspectrograms are calculated with n_fft=1024, sr=32000, hop_length=320, n_mels=64. 
    - Training and inference are performed on 30-second clips. Secondary labels are treated the same as the primary label.
    - The waveforms are augmented with Gaussian Noise, Gaussian SNR, Gain, Pink Noise, some environment noise (rain, insect, etc), and nocall segments from training soundscapes.
    
- [ 8th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243756)

    - Weighted blending of several CNNs with classification heads for SED task. All the backbone models are from EfficientNet families and EfficientNet V2 families. 
    - Train the models with either 20s chunks or 5s chunks. 
    - For inference, predict on 40sec chunks and apply two thresholds.

- [ 9th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243324)
    - Used 5-7 second clips for training. 
    - Gave lower weight to secondary predictions and used modified mixup just likes last year's 1st and 3rd place solutions.
    - Melspecs with different temporal resolution (hop_length - 200 and 320)
    - resnest50, efficientnetb0 and densenet121 backbones
    - Noise augmentation (white noise, pink noise, band noise, nocall clips).

- [ 11th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243360)
    - https://github.com/jfpuget/STFT_Transformer
    - [Paper](https://github.com/jfpuget/STFT_Transformer/blob/main/CEUR-CPMP.pdf)
    
- [ 12th Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/244827)

    - Train on weakly-labeled focal recordings from xeno-canto, predict on soundscapes in 5-second windows.
    - All of the models are SED models trained on random 30-second crops, using foreground and background labels as binary targets (treating foreground and background the same)
    - A vanilla CNN, a small ResNet, and PANN's Cnn14.
    - Training data was augmented with bird-free background noise from two public datasets.
    - the set of species for a recording is established by predicting on 30-second windows (which matches the training crop length) with 50% overlap and a threshold of 0.5
    - The species per 5-second window are established by predicting on that window with a threshold of 0.15 or 0.08, limited to the set of species established for the recording

- [ 18th Place Solution - Part 1](https://www.kaggle.com/c/birdclef-2021/discussion/243343) [Part 2](https://www.kaggle.com/c/birdclef-2021/discussion/243671)
    - Sequence based model trained on weak labels
    -  Multi-head self-attention applied to entire sequences
    - Train-Segment-Shift steps: generation of PL, building a segmentation model, and domain shift mitigation.
    - Rainforest noise
    - postprocessing based on 2.5s shifted sequence

- [ 22nd Place Solution](https://www.kaggle.com/c/birdclef-2021/discussion/243583)
    - Weighted ensemble of 3 groups of models (CNNs + SED) with different backbones, training procedures, durations etc + PP (threshold optimisation)
    - Mel-spectrograms: n_fft=2048, n_mels=128, with diff hop_lengths = [375, 512, 878] 5, 7, 10 sec audio crops, started with 3 channels but towards the end used single channel mels
    - Use of secondary labels. Pink + white noise. Use Time-Freq masking. Mixup / Mixor (for some of them)
