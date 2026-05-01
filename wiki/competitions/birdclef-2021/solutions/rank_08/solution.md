# 8th place writeup

- **Author:** Hidehisa Arai
- **Date:** 2021-06-03T22:58:55.920Z
- **Topic ID:** 243756
- **URL:** https://www.kaggle.com/competitions/birdclef-2021/discussion/243756
---

Thanks to Kaggle and the hosts to hold an interesting competition. This competition was quite similar to the one held last year, Cornell Birdcall Identification, but was improved also from the last one.

Along with this post, we also made the [inference notebook](https://www.kaggle.com/hidehisaarai1213/birdclef2021-infer-between-chunk) public, so please refer to it if you are interested in the details of model and/or post-processing.

## Solution summary

Our solution is weighted blending of several CNNs with classification heads for SED task. All the backbone models are from EfficientNet families and EfficientNet V2 families. We train our models with either 20s chunks or 5s chunks. For inference, we predict on 40sec chunks and apply two thresholds.

## Preprocess

No special things - used log-melspectrogram (We used torchaudio). Most of the models used
n_fft=2048, sr=32000, hop_length=512, n_mels=256. Only two models used n_mels=320.

## Models

We used 29 models with SED heads. They are almost the same architecture as that used in [my public Notebook](https://www.kaggle.com/hidehisaarai1213/pytorch-inference-birdclef2021-starter).

## Augmentations

We used Gaussian Noise, Pink Noise, and Volume Control for all the models. We found that PitchShift works well, however it puts a lot of load on CPU, therefore only a few models in our ensemble use PitchShift. We also found mixup works, but with the similar reason, we didn't use this for our final models.

## Training

We use BCEFocal2WayLoss which was introduced in [my training Notebook](https://www.kaggle.com/hidehisaarai1213/pytorch-training-birdclef2021-starter). We use secondary_labels along with primary_label and weighted the same. Some of our models are used 2stage strategy - in the first stage we train our model in a usual manner. Then we make the models predict on out-of-fold clips and get soft pseudo-labels on the whole training data set. In the second stage, we use the pseudo labels to mask the loss term for some of the classes.

## Inference

We make the models infer on 40s chunks. Basically, the longer the input chunk, the better. Of course, score saturate when it gets longer, so we chose 40s which was in a good balance between memory consumption and performance. As a kind of TTA, we also make the model predict for the chunks that overlaps with the previous chunk. For example, our models first predict for 0s - 40s, then we feed the models to predict for 20s - 60s, and so on. 

## Ensemble

After we get predictions for 40s chunk we apply weighted blending. The weights are decided using optuna. When we search for these weights, the thresholds (NOTE: we used two different thresholds. Described in the section behind) are also included as hyperparameters.

## Postprocessing (Thresholds search & masking)

We used two different kind of thresholds - call threshold and nocall threshold. All the predictions that exceed call threshold is labeled as positive. If all the predictions in the 5s chunk does not surpass nocall threshold, we always add `nocall` label. Therefore, for some prediction we might get prediction like "moudov nocall". To search for this threshold we simply used grid search.
We then mask out some species that should not exist in that site. This is a rule based post-processing.

## Validation

To match the nocall ratio of the public, we used
overall_f1 = 0.54 * nocall_f1 + 0.46 * call_f1
It turns out that CPMP also used this validation scheme.

## Things that didn't work for us

Quite a lot of things. We tried many backbones, augmentations. We also searched for better ways to use secondary_labels, but in the end, we found treat the secondary_labels as the same as primary_label is the best. We also worked for using the location information. We tried using location information by OHE encoding but it didn't help. We also tried made a table that shows which species might appear in the four locations(SNE/SSW/COR/COL) and used that to train location-wise model, but it wasn't effective also.