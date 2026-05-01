# Sub 0.2 solution

- **Author:** Stanwar
- **Date:** 2017-12-18T00:10:31.343Z
- **Topic ID:** 45918
- **URL:** https://www.kaggle.com/competitions/spooky-author-identification/discussion/45918

**GitHub links found:**
- https://github.com/rsennrich/subword-nmt

---

Okay I didn't quite manage that but I'm sure we'd all love to hear from those that did! (Please do chip in!)

Here's an outline of how I got 0.24:

Framework

* Main basis was an ensemble. There was a fantastic NLP ensemble function in line 45 of [Nikita's kernel](https://www.kaggle.com/sandpiturtle/eda-fe-nb-xgb). I was feeding everything into that (there was some nice Spacy work in there too).
* Marco's [cracking tuning kernel](https://www.kaggle.com/marcospinaci/talking-plots-2-adding-grammar) contained a great basis for parameter tuning. 

Combined Models

* Various [methods from Abhishek](https://www.kaggle.com/abhishek/approaching-almost-any-nlp-problem-on-kaggle/). I mostly stuck to combinations of CountVectorizer, TFIDFVectorizer, MNB, BNB, LR. I explored GRU Neural Networks but timed out working them into my ensemble. 

* I was Impressed with [NZW's FastText work ](https://www.kaggle.com/nzw0301/simple-keras-fasttext-val-loss-0-31) and how well it compared to NNs with Glove.

Added Some features

* Lots of stuff in this [popular kernel by SRK](https://www.kaggle.com/sudalairajkumar/simple-feature-engg-notebook-spooky-author)
* Took a a condensed version of [Oleg's very thorough work](https://www.kaggle.com/opanichev/handcrafted-features)
* Made a start adding a load of [useful stuff by BuryBuryZymon](https://www.kaggle.com/maheshdadhich/creative-feature-engineering-lb-0-35), albeit timed out - no adding blind.

Please chip in with your own solution.

For those that cracked the 0.2 or even 0.1 barrier - many congratulations. I'd be really grateful to hear how you did that (and I'm sure many others would be too)!