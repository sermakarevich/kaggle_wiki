# 1st place "mostly" unpredictable solution

- **Author:** Art Kulakov
- **Date:** 2020-10-07T10:18:13.433Z
- **Topic ID:** 189346
- **URL:** https://www.kaggle.com/competitions/osic-pulmonary-fibrosis-progression/discussion/189346

**GitHub links found:**
- https://github.com/artkulak/osic-pulmonary-fibrosis-progression

---

Hi all! I am really happy to be among the top scorers of this competition, even though I didn't expect that much. My best solution is heavily based on [this notebook](https://www.kaggle.com/khoongweihao/efficientnets-quantile-regression-inference) so kudos to @khoongweihao

**Introduction**

You might have noticed that during the competition there were a lot of public notebooks where authors just tuned the hyperparameters of the notebook mentioned above. When I started to solve this competition I noticed some unlogical parts in the notebooks, which for some reason resulted in a high score on the public leaderboard. My initial hypothesis was that on the private leaderboard those notebooks should fail, which turned out to be true. 

Here are some of the things that I have noticed:

- Usage of the "Percent" feature, there were even discussions on the forum about the usefulness of this feature. While it wasn't obvious if it was really useful or not I decided not to use that
- Strange blending weights for the models. To my mind, it was very illogical to give such a huge weight to the EfficientNet models because of 2 reasons. Firstly, we had only around 200 patients in the training set. Secondly, models were trained on the random slices of the initial 3d CT scans, which isn't a really reliable technique. 

**Validation**

I tried different techniques of validation and none of them really correlated with the leaderboard. Finally, I stopped on the following validation scheme:

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F2139711%2Fe2fa663a66bb474595bbeb7b88fd7b7e%2Fscreen1.png?generation=1602065497962232&alt=media)

Even though I didn't notice any correlation with the public lb, I decided that this approach should be close to the one used in this competition for scoring. After creating this validation, if my model scored badly both on my validation and leaderboard - I disregarded it. But in terms of selecting the best submissions, it was still a black box for me.

**Training, models, and final solution**

I have tried a lot of things (I will add more about this below), but ironically the backbone to my best solution turned out to be this [kernel](https://www.kaggle.com/khoongweihao/efficientnets-quantile-regression-inference) :)

Speaking about my final solution, here is what I have done to achieve this score. Firstly, I trained both models (Quantile Regression + EfficientNet b5) from scratch. For both models, I lowered the number of epochs. For effnet I decided to train for 30 epochs and for quantile regression for 600 epochs. Then, I changed the architecture of Quantile Regression a bit, because on validation my architecture worked better. Apart from that, I removed all the "Percent" related features for both models, it turned out that it gave a huge boost on private lb for me. The hardest decision was how to choose the weights for the blend. Well, I just decided to give a slightly higher weight to Quantile Regression because for me it seemed to work better. Finally, I did some more improvements for the backbone notebook, for example, there was a part with the quantile selection based on the best loglikelihood score for the EfficientNet models. This part took ages to finish and moreover, for me, it looked like not a good decision, so I have just set the quantile to 0.5 and didn't select anything, this allowed my Inference notebooks to run in just 3 minutes total.

Also, I would like to give a small tip, on how I tend to select submissions and verify the prediction correctness, in general, this helps me a lot. When I have trained the new model and receive the submission file, I always draw distribution plots of prediction values, along with plots for predictions themselves. Here is how they look like:

 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F2139711%2Fdb8ced80a746d1946238e60ba981273a%2FUntitled.png?generation=1602065623926772&alt=media)

These are plots for the test set "Confidence" for a subset of my models, sometimes by looking at those plots you can identify strange model behavior and find a bug. In general, I always analyze the predictions really carefully and build a lot of graphs

**What didn't work**

As I have said I have tried a lot of stuff, but it almost always worked badly both on LB and CV. Here are a few things:

- Calculated lung volume with methods from the public notebooks and passed it as features for both models
- Tested other models, XGBoost, Log Regressions on tabular data. Thanks to my CV it immediately turned out that trees do not work here, so I didn't do anything with trees since the beginning of this competition.
- Since I was testing simple models, my 2nd selected submission was a really simple logistic regression model, which by the way landed in the bronze zone
- Augmentations for the CT scans worked bad, maybe I should have spent more time testing them
- Histogram features of the image didn't work either
- If you have analyzed model outputs, you might have noticed those spikes (both for Confidence and FVC)

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F2139711%2Fd0538eb2a86d7017f0042c79694ac4de%2FUntitled%20(1).png?generation=1602065688923432&alt=media)

It made total sense to remove them, but it didn't work on my validation, so I left it as is. It turned out it wasn't working on the private test set as well.  Though, I am still confused about the reason why it happened.

**Final words**

This is my first gold on Kaggle and I am really happy about that. I am also happy about this huge shake-up which helped me land in the first place, which I wasn't expecting. I would like to thank all the Kaggle community for making so many notebooks public and being active on the forum! Without you guys, I wouldn't have learned that much during this competition and all other previous ones.

And one last thing, don't ever track your public LB score, this mostly helps ;)

Below I will attach links to my final submission notebooks, along with Medium writeup and Github repo.

[1st Place notebook](https://www.kaggle.com/artkulak/inference-45-55-600-epochs-tuned-effnet-b5-30-ep)

[Bronze zone very simple solution](https://www.kaggle.com/artkulak/simple-logreg?scriptVersionId=44081090)

[Medium writeup](https://medium.com/@artkulakov/how-i-achieved-the-1st-place-in-kaggle-osic-pulmonary-fibrosis-progression-competition-e410962c4edc)

[Github repository](https://github.com/artkulak/osic-pulmonary-fibrosis-progression)