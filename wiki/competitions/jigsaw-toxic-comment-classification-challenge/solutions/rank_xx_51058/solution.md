# The Good, the Bad and the Blended

- **Author:** Tilii
- **Date:** 2018-03-04T20:48:15.080Z
- **Topic ID:** 51058
- **URL:** https://www.kaggle.com/competitions/jigsaw-toxic-comment-classification-challenge/discussion/51058

**GitHub links found:**
- https://github.com/MLWave/Kaggle-Ensemble-Guide

---

We often get questions in competitions about combining models. How good does a model need to be in order to be included into ensemble? Why do models need to be “diverse” in order to blend well? (And on the issue of diversity, is that another one of those myths devised to promote political correctness?) What is the best way to combine models?

Let’s start with plumbing. You need a plumber, and you find one that has 4.5 stars rating (out of 5) and charges $100 to do the job. Now I offer you two plumbers, each with 4 stars rating, that charge $75 apiece. My selling point to you is that they would visit one at a time, and the second plumber will fix whatever the first didn’t do right. You laugh at me and take a rock-star plumber. Why would you spend 2x the time and 1.5x the money when the first plumber would probably do the job just fine?

Let’s start with the same premise, but now I offer you 4 plumbers. Each has a 3 star rating, so they charge $23 apiece. They would come to your house together, work as a team, and fix your problem faster and for less money. You think about it for a second, because it would be nice to save $8. In the end, you decide to go with your rock-star plumber because: a) he must be good if he is charging $100; b) other 4 plumbers can’t be as good or else they would be charging more. Even though you are probably right on both counts, that still doesn’t guarantee you made the best choice.

In most societies there is an unwritten rule that a single expert is always better than 3 so-so experts combined. But let’s see if that holds for predictions we have to make.

Below is a simple example of predicting 10 digits that are evenly split between 1 and 0.

    1111100000	Ground truth
    1110100000	Strong learner (90%) Best at predicting 0s
    
It seems like we have a very good model – a good expert, if you will. This model is perfect in predicting 0s, and pretty good at predicting 1s.

Now we take three weak models, none of which are better than 70% in predicting digits.

    1111100000 	Ground truth
    1011110100 	Weak learner (70%) Good at predicting 1s
    1101000010 	Weak learner (70%) Good at predicting 0s
    0110101001 	Weak learner (60%) Not good at predicting anything
    1111100000 	Vote average of weak learners (100%)
    
We take the average vote of their predictions since none of them are very good. Amazingly, we get a prediction at 100% accuracy. Is this a setup devised by yours truly in number selection, or does it actually hold in real life?

It is fairly intuitive that blending two good models will again yield a good model, and it also makes sense that the result could be better than either individual model. It is not so obvious that blending a good and a bad model could yield a better result. It is even less obvious that blending 3 bad models could yield a really good model, but that is the case.

This phenomenon is often referred to as [__the strength of weak learners__](http://rob.schapire.net/papers/strengthofweak.pdf). This doesn’t mean that combining any 3 weak learners will result in a great model. A complementary expertise is needed. If you get 3 individuals with mediocre expertise that overlaps 95% between them, that would mean that each brings in only 5% unique knowledge compared to their union. On the other hand, 3 WEAK AND DIVERSE experts that overlap 70% in their knowledge and bring 30% of unique expertise each, are likely to blend into a good model. That is exactly the case with 3 weak learners I used in the example above: one of them is equally good/bad at predicting everything, while the other two are good at predicting 1s and 0s, respectively.

Back to our original questions.

__How good does a model need to be in order to be included into ensemble?__ I will give a general response, and leave it to you to find a formal proof (I will provide several links). ANY MODEL that predicts better than random guessing can be valuable in an ensemble. However, that doesn’t mean that EACH MODEL that predicts better than random guess is useful.

[__Link 1__](https://en.wikipedia.org/wiki/Ensemble_learning)

[__Link 2__](https://stats.stackexchange.com/questions/13597/on-the-strength-of-weak-learners)

[__Link 3__](https://stats.stackexchange.com/questions/150995/how-to-combine-weak-classfiers-to-get-a-strong-one)

[__Link 4__](https://stats.stackexchange.com/questions/82049/what-is-meant-by-weak-learner)

__Why do models need to be “diverse” in order to blend well?__ Applied to this competition, this can be rephrased: is it worth including your 0.96 model when you already have a 0.985 model? The answer is that it may or may not be. It is worth considering both of them if they are diverse enough - that is, if they are not too close in how they predict. If the models have Pearson correlation &gt; 0.99 and a Kolmogorov-Smirnov statistic &lt; 0.01, you are not likely to get much benefit by blending them. A very loose rule-of-thumb: you want models that have Pearson &lt; 0.95 (&lt; 0.9 is even better) and a K-S statistic &gt; 0.05 (&gt; 0.1 is even better). This [__script__](https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge/discussion/50827) may help you in deciding what models to use for blending.

To couple the answers to two previous questions: it matters less how “good” or “bad” a model is when considering its inclusion into ensemble. It matters more how diverse it is with regard to other models. If you only tried bacon and maple syrup individually - and even assuming that you like how they taste - it probably wouldn’t occur to you that maple and bacon blend well. Yet they do – the Blended can be better than the Good and the Bad individually.

__What is the best way to combine models?__ I think this is worth a separate discussion, though I’d be happy if someone wants to take over. I’ll just get us going by saying that we can combine models based on known ground truth (train data), or based on perceived and partial truth (LB scores). You can’t be both Team Edward and Team Jacob: it’s either doing it right, or finding blending combinations that will have you sitting pretty on the LB, even if ever so temporarily.
