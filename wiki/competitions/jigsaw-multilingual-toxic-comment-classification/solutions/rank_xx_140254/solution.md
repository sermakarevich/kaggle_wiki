# Insights on achieving 0.9383 without translating data

- **Author:** xhlulu
- **Date:** 2020-04-01T04:00:44.607Z
- **Topic ID:** 140254
- **URL:** https://www.kaggle.com/competitions/jigsaw-multilingual-toxic-comment-classification/discussion/140254

**GitHub links found:**
- https://github.com/facebookresearch/XLM

---

Hello.

Some of you might have just noticed me releasing my [XLM-Roberta notebook](https://www.kaggle.com/xhlulu/jigsaw-tpu-xlm-roberta) that achieved 0.9383. Since the notebook takes a while to run, I wanted to share my insights in making this notebook as a discussion post (I'll integrate this to my notebook later):
* **Use a state of the art multilingual transformer**: As you may know, mBERT has been around for a while (almost 2 years now). Since it was released, a lot of research has been done on improving the pre-training step in order to create a strong cross-lingual language model. One major paper in that subject is [Cross-lingual Language Model Pretraining
](https://arxiv.org/pdf/1901.07291.pdf) which introduced the XLM model. It was then further improved through efficient pretraining in [Unsupervised Cross-lingual Representation Learning at Scale](https://arxiv.org/abs/1901.07291); this last model is called *XLM-Roberta*, which is what I used in my notebook. It is available in the transformers library, so it was very easy to set up.
* **Balance your data**: The training data set consists of over 2M data points, but it is heavily unbalanced since it only has around 120k positive labels. In order to limit training time, I selected all of the positive labels, and subsampled the negative labels such that I have in total 400k labels, which is a lot closer to the class frequency of the validation labels.
* **Train your model on the validation set**: I trained two epochs on the 400k training samples, followed by 2 more epochs on the relatively small validation set. My hypothesis is that this two-steps process improves the model's ability to first learn the underlying structure of toxic comments (by training on 400k english comments), then adapt those learned structures to discriminate other languages from the validation set (Turkish, Italian, Portuguese, etc.).
* **Translation is not the (only) solution**: Although notebooks have shown great results by translating the test set, I decided to stick to my guns and focus on training a cross-lingual model. I'm sure that people will find ways to improve this model through translation, but I think that if we were to deploy a toxicity detection model in production, we won't always have the luxury to request Google translate API calls or run two transformers in parallel. Additionally, Google translate might not yield good results for low-resource languages (e.g. Swahili), but models like XLM-R might still perform fairly well.