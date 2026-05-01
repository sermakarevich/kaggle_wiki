# An Alternative Approach - Compare Excerpts

- **Author:** Chris Deotte
- **Date:** 2021-08-03T02:25:45.263Z
- **Topic ID:** 257446
- **URL:** https://www.kaggle.com/competitions/commonlitreadabilityprize/discussion/257446
---

# Not Final Solution
Note that this discussion post is not our team's final solution. It is just a fun idea. Our team final solution is posted [here][3]

# Fun Idea - Alternative Approach - Excerpt Comparison
I would like to share an alternative way to approach this competition. All public discussions and notebooks used regression to predict the competition target. However the competition target is actually information from pairs of excerpts. So we can use binary classification instead.

# Common Approach
![img](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/one.png)

# Comp Targets are Bradley-Terry values
The competition targets are Bradley-Terry values. Therefore given any two pairs of excerpts, we can compute the probability that excerpt 1 is easier to read than excerpt 2. Given `t1` is target for excerpt 1 and `t2` is the target for excerpt 2, then the probability that excerpt 1 is easier to read than excerpt 2 is. (as seen on wikipedia [here][1])

$$ prob = \frac{exp(t_1-t_2)}{1+exp(t_1-t_2)} $$

Thus we can build a model that takes an input of two excerpts and outputs a probability with classic binary classification head. Thus we can train a model with random pairs of excerpts and create a new target based on the above formula

# Alternative Approach
![img](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/two.png)

# How to Convert Probabilities into Comp Targets
After we train our model, here is an example how to do inference. We randomly compare an unknown test excerpt with a known train excerpt. Let's say the known train excerpt has `target = -2`. And let's say our model predicts that the test excerpt is easier to read with `probability = 0.7`. Then

$$ \text{test target} = \text{train target} - \log{(\frac{p}{1-p} )} = -2 - \log{(\frac{0.7}{1-0.7})} = -2.85 $$
 
![img](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/three.png)

# Starter Notebook
I posted a starter notebook [here][2] which scores private LB 0.477 and public LB 0.500 using RoBERTa-Base. This model can be improved a lot.

# EDA
Lastly, here is some fun EDA from a trained model. Given an unknown validation train excerpt, we can compare it to some known train excerpts. Then we can plot the (1) blue histogram of train targets the model says are less (2) orange histogram of train targets the model says are more (3) black line of validation true target. From these plots, we see that our model truly learns to correctly predict whether excerpts are more or less easy to read.

![img](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Aug-2021/four.png)

[1]: https://en.wikipedia.org/wiki/Bradley%E2%80%93Terry_model
[2]: https://www.kaggle.com/cdeotte/sentence-compare-approach-0-495/
[3]: https://www.kaggle.com/c/commonlitreadabilityprize/discussion/260800