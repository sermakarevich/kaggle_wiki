# 9th solution(with github code): Laplace distribution noise likelihood optimization

- **Author:** ryomak
- **Date:** 2021-11-04T10:51:10.463Z
- **Topic ID:** 285353
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285353

**GitHub links found:**
- https://github.com/ryoma-k/GBVPP_Public

---

# 9th solution: Laplace distribution noise likelihood optimization

[github code](https://github.com/ryoma-k/GBVPP_Public)

[update 21/11/8] I found a related paper.  [Estimating the mean and variance of the target probability distribution](https://ieeexplore.ieee.org/document/374138)

Congratulations to the winners! Thank you also to the host for organizing the competition.

I am a first-year master's student in [Harada Laboratory](https://www.mi.t.u-tokyo.ac.jp/).

The solution is basically based on nakama's [notebook](https://www.kaggle.com/yasufuminakama/ventilator-pressure-lstm-starter).
The changes are
1. changed L1 loss to likelihood loss (0.1095 on Public LB for 20 model ensemble)(10 fold & all with 10 seed)
2. pseudo labels using test data (0.1068 on Public LB)

In the following, we will discuss the first one, minimization of the L1 norm assuming Laplace distribution as the error.

## Optimization using the Laplace distribution

To begin, the usual L1 loss is equivalent to likelihood maximization assuming an equivariant Laplace distribution at each time for the error distribution.

$$
p(x) = \frac{1}{2b}\exp{(-\frac{|x - \mu|}{b})}
$$

$$
L_{1} = | x - \mu |
$$

$$
L_{laplace} = - \log{p(x)}= \frac{|x - \mu|}{b} - \log{\frac{1}{2b}}
$$

Then

$$
\frac{\partial}{\partial x}L_{1} = const. \frac{\partial}{\partial x}L_{laplace} 
$$

Now, for this data, as pointed out in some of the notebooks, increasing the training data resulted in better CV scores. This may be an indication that the situation is prone to overtraining.

Then I thought this might be due to the fact that we assume equal variance as the variance of the error, meaning that it might be more difficult to predict accurately at some times than at others.

So I assumed that the variance for each time was different.
Therefore, I decided to output not only the predicted value x but also the predicted variance b from the model. The final loss is

\begin{align}
L_{laplace} &= \Sigma_{i=0}^{80} - \log{p_{i}(x)} \\\
&= \Sigma_{i=0}^{80} - \log{(\frac{1}{2b_{i}}\exp{(-\frac{|x_{i} - y_{i}|}{b_{i}})})})
\end{align}

This loss increased the score by more than 0.01.

<img src="https://user-images.githubusercontent.com/45588624/140300890-f89b5c3d-6239-4f42-9b95-1aec0c474fc4.png" width=50%>

<img src="https://user-images.githubusercontent.com/45588624/140300044-7dba94d8-c54b-422f-a306-568165171c19.png" width=50%>

```
    def masked_laplace(self, outputs, labels):
        mask = labels['mask']
        y = labels['label'][mask]
        x = outputs[...,0][mask]
        b = outputs[...,1][mask]
        p = 1 / (2*b) * (- (x - y).abs() / b).exp()
        loss = - torch.log(p + 1e-12)
        return loss.mean()
```

The parameters are noted below.

```
Optimizer: AdamW
lr: 5e-3
Scheduler: MultiStep(gamma 0.1)
Iteration: 550,000(steps at 400,000 / 500,000)
batchsize: 256
gradient norm: 50

model(based on nakama's notebook)
hiddensize: 128
num_layers: 3
```

I spent the last two weeks augmenting the data and looking for leaks, but I couldn't improve my score.

It was a simple task, but the competition was challenging and fun to analyze.
I am happy to have won the gold medal.

Finally, I would like to thank the Harada Laboratory for lending us their computing resources.

Thank you very much, everyone!