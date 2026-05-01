# 1st Place Solution

- **Author:** Pascal Pfeiffer
- **Date:** 2021-08-19T00:20:44.063Z
- **Topic ID:** 266385
- **URL:** https://www.kaggle.com/competitions/seti-breakthrough-listen/discussion/266385

**GitHub links found:**
- https://github.com/bbrzycki/setigen

---

Thanks to Kaggle and Berkeley SETI Research Center for this interesting competition. In the following, we want to give a summary of the winning solution of Team Watercooled. As always, thanks to all team members contributing equally to the solution.
@philippsinger @christofhenkel @ilu000

# Summary
Our solution is based on large state-of-the-art classification models that were fine-tuned for this specific task. We pre-processed images by cleaning the backgrounds to boost signal to noise ratio. During training, we employed heavy augmentation in the form of Mixup. For faster training iterations, we only used the ON-channels. We only rely on provided competition data and do not utilize any external data. We additionally augment the training data with an extra signal that only appears in test files -- an “s-shape” signal -- by using a randomized signal generator. 

# Cross-Validation and Preprocessing
The CV setup for this competition was quite straightforward, using a 5 fold split on the new training data. We also found that the old leaky data was still giving us a significant boost if used for training, so we added the full old train and old test data to each training fold. To reduce the impact of leakage in the training as much as possible, we cast to float32 and subsequently applied a channel normalization after loading an image. 

# CV/LB gap
As most participants, we experienced major differences between CV and LB scores early on in the competition. While this is in theory not necessarily always an issue, LB might just be harder (and it certainly is), we did not observe clear correlation between higher CV and higher LB. This led us to explore different ways of understanding these differences and trying to account for them. Our big gap to second place on LB appears to mostly be based on these insights and we elaborate them next.

# The magic #1
As mentioned, we observed that certain models exhibit significant different LB scores even though their CV scores were similar. That led us to start investigating single predictions, where different models with different LB scores disagree. After comparing several models, we observed that better LB models had much higher probabilities for images with an “s-shape” signal as shown below. 

![s-shape in test](https://i.imgur.com/9mE6ptH.png)

That type of signal only appears in the test set and some models were able to identify the signal as atypical, while others were not. It was later also confirmed by hosts that test data contains additional type(s) of signal. To better predict these signals and better generalize to the test data, we added a signal generator (code base adjusted from https://github.com/bbrzycki/setigen) which adds those signals to the training set. We tuned the probability (p=0.01) and randomized the shape and signal to noise ratio for maximum LB score while making sure that CV score stays constant. An example of such an injected signal is shown in the plot below. 

![s-shape injected](https://i.imgur.com/SCsiLeo.png)

# The magic #2
Many noticed a large jump in our public leaderboard score a few weeks before the competition ended. We were already at a decently high score close to 0.800, which was 2nd place on LB at that time, and we were quite confident to further improve our solution as we were only subbing very simple single-fold blends and haven’t even turned our attention to further advancement like pseudo tagging which appeared to hold much promise in this competition. To further improve our solution, we continued to investigate the large CV/LB gap that was still present after injecting the s-shaped signal. 

One obvious aspect in this competition is that the background between train and test data is very different. This is not only imminent from visual inspection or simple binary classifiers that can easily distinguish between train and test, but also from early pseudo tagging experiments we conducted. Here, we only added very certain target=1 samples from test to train, and while CV looked good, our models suddenly only predicted target=1 for the whole test, meaning that the models perfectly learned that target=1 is always from test. 

So we started to speculate that the models sometimes focus too much on the background rather than the signal. In the plot below, we exemplary show the histogram of our output logits grouped by train similarity. Here, train similarity is just based on image data (mean, std, unique counts, min, max), but it was clear that the models are more certain if they “know the background”. Thus, we explored methods to reduce the impact of the background noise or reduce overfitting on the background noise.

![train_like vs not_train_like](https://i.imgur.com/V9BxbeT.png)

Further investigations revealed that there even was significant overlap from one image to another. This means that the model could also potentially overfit to single backgrounds if it only sees target=0 or target=1 for that background. As a result of this investigation, we decided to attempt to remove some common background artifacts from the data (i.e. clean the data), to increase the signal and reduce the noise and overfit potential. 

However, It is far from trivial to utilize this property due to image-wise channel normalization. One cannot just compare raw values from one image to another. To allow for comparison between images, we normalized per column and calculated the mean pixel difference of the first column of each image to all other images and columns. Due to rounding errors and possible signals in the columns, we received column distances greater than 0. We utilized the overlaps to increase signal to noise ratio, by replacing the original data with the difference of the normed regions between multiple matched samples. This induces shadowing (difference is much smaller than 0) from signals that are present in the matched samples, which our models were able to distinguish from actual signals. In the plot below, the difference of the normalized overlapping region between two samples is shown. The yellow needle (values > 0) originates from sample 1, and the blue needle (values < 0) originates from the matched sample. 

![match shadow](https://i.imgur.com/XxC4lDI.png)

Based on this process, we attempted to clean all images where possible; see the following examples:

Original sample with signal:
![Original sample with signal](https://i.imgur.com/1y9kpMs.png)
Cleaned sample with signal:
![Cleaned sample with signal](https://i.imgur.com/CemLefI.png)

Original sample without signal:
![Original sample without signal](https://i.imgur.com/VSE7nxC.png)
Cleaned sample without signal:
![Cleaned sample without signal](https://i.imgur.com/STPDRyi.png)

Originally, when we started cleaning the data, we just quickly attempted to use existing models trained on the uncleaned data and augment inference with the cleaned data. Immediately, we saw big boosts on LB giving us the 0.853 score. As this was already a significant difference to the next highest score on LB, we contacted Kaggle to elaborate on our approach and to confirm that we can continue using it. After that, we started to directly utilize the cleaned data in our modeling approach, to further boost our performance significantly.

# Models
As we were very confident about our solution, we decided against submitting huge blends or usage of pseudo labels, thus rendering our solution much better suited for actual use in the field. Our best final submission is thus based on a single fit on the full data.

Our model architecture and training rechime works both for uncleaned and cleaned data (i.e. nearly duplicating training data). Consequently, we decided to train the data on all data available:
- Old train (uncleaned & cleaned)
- Old test (uncleaned & cleaned)
- New train (uncleaned & cleaned)

For inference, we always pick the cleaned image, if available, and otherwise the uncleaned image.

Early, we discovered that norm-free models exhibit slightly better CV/LB correlations, probably also due to the lack of batch norm that can be influenced by data distributional differences. Our final best model used an eca_nfnet_l2 backbone and trainable GeM pooling. 

Model and resolution wise we saw on CV that the bigger the better. Hence, as mentioned earlier, we feed the full image with only concatenated ON channels in and do not do any resizing. 
To further “enlarge” the images we change the model stride of the first conv layer to (1,2), which is a common trick used in computer vision competitions to basically further enlarge image resolution. That allows the model to train on a higher resolution through the backbone. Christof and Philipp used the same trick in ALASKA2 Steganalysis competition, motivated by the very similar data setup (find hidden data in an image). Training time of this “high resolution” model is about 15h on 8xV100 using DDP.

![model](https://i.imgur.com/WdbhFTB.png)

We train the model for 20 epochs, and apart from random vertical flip, we also employ mixup. We randomly mix two images with drawing from the beta distribution with alpha=beta=5, so mostly equal blend. We always take the maximum of both labels as the final label should always be target=1 as soon as there is some form of a signal in the data. We only mix between uncleaned and cleaned images respectively. What we also found helpful, is to re-normalize the images after mixing, to keep the nature of the data intact for inference. We also employ 4xTTA (regular, hflip, vflip, hflip+vflip).

Our final single fold validation score is 0.976 with a public LB score of 0.965 and private LB score of 0.964 (nearly closing the cv/lb gap). The fullfit (trained on all data with the same parameters) scores 0.967 public LB and 0.967 private LB.

# Outlook
We already had a very good solution with a public LB score close to 0.800 before starting to additionally clean the backgrounds in images. We quickly realized that this has a major impact on the solution and focussed our efforts on utilizing the information to its fullest extent. Thus, bound by long training times, we did not explore every approach: In the early stage of the competition, we also trained models with a kind of self attention based on the OFF-channel activations. While not yielding better scores on its own, this proved to be valuable when used in blends as it seems to add diversity. One other thing we noticed is that pseudo labeling has a positive impact as it may help with the train/test domain shift. We also explored additional techniques and research to tackle domain shift.
