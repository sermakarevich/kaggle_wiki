# 4th-place solution: Hacking the PID control

- **Author:** 🐢 Jun Koda
- **Date:** 2021-11-04T02:39:25.203Z
- **Topic ID:** 285278
- **URL:** https://www.kaggle.com/competitions/ventilator-pressure-prediction/discussion/285278

**GitHub links found:**
- https://github.com/CohenLabPrinceton/pvp

---

The input `u_in` is controlled by the proportional–integral–derivative (PID) method, linearly dependent on the target measured pressure. The organizer explained in their paper [1] that they did this for safety reasons, and avoid arbitrary input. I reversed this mapping and get the exact values for about 30% of the data. I do not have my own strong model for the rest 70% and that must be the difference from the 2nd and 3rd teams.

Since my technique overlaps a lot with the existing 1st-place solution, I start from my personal recollection; the technique is in the next section.

## Recollection

I first thought this is a physics time-evolution problem and tried some ordinary differential equation type recurrent network `dq/dt = F(q, u_in)`. This remembers the past but does not use the future `u_in`, and I only got around scores of 0.5.

Although @hengck23 raised the [question](https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/277847) at early stage, I assumed `u_in` is a fixed function and nonsense to use measured pressure for u_in for a competition to predict p. I was not freed from this (plausible) bias until about a week before the deadline. I do not why, but I forgot to read the organizer's paper for a long time.

One day,  I simplified the problem to predict p[1] or p[1] - p[0] only, and realized that LSTM models predict p[0] extremely accurately. From u[0], R, and C, we can only predict MAE error ~0.5, but LSTM model can easily achieve 0.15. 
There was already [an excellent question and answer](https://www.kaggle.com/c/ventilator-pressure-prediction/discussion/279384#1549448)  by @rajkumarsinghakonwar and @pcjimmmy but I didn't realize until I found it out by myself. 

I continue to think `u_in` is fixed and searched for some magic that might come from experimental equipment or the conditions, such as the atmospheric pressure or temperature of the day. Around a week ago, I finally read the paper and learned about the PID control.

##  PID controller

The PID controller has a target pressure, `p*`, and the input is proportional to the error `e = p* - p` and the integral of the error, where `p` is the target variable we are looking for:

```
e[t] = p* - p[t]
u_in[t] = Kp e + Ki I[t]
```

The target values are constant in this competition and Kp and Ki are constant parameters. The derivative term, "D" in PID, is not used for the data.

An important technical detail is that the integral is actually a moving average with exponential decay [2]:

```
dt[t] = time[t+1] - t[t]
s[t] = dt[t] / (dt[t] + rc) 
I[t] = (1 - s[t-1]) I[t-1] + s[t-1] e[t]
```

rc = 0.5 is 0.3 in the source code [2], but looks like it is 0.5 here.

## Solving p from u_in

Although PID control is extremely simple, it is not trivial to invert u_in(p). The constants are not unique and the initial integral I[0] is not always reset to 0 (seems about 1/5 are 0). I exploit the discreetness of Kp, Ki, p*, and, p, which are written in the paper but can be measured from the training data, too.

```
for all Kp, Kp, p*, and, p[1]:
  solve for I[0] using the equations above
  solve p[t] iteratively from I[0]
```

I wrote the nested loop in C++ and the brute-force attack takes only 5 minutes for all the test data.

Not all p[t] can be solved exactly:

- About half the data includes additional piecewise-linear u_in and I was not able to handle these
- When u_in is clipped to 0 or 100 the information is lost. One can restart the search beyond the overflow but I did not have time.

I use the pressure that has the expected discreteness with threshold 1e-12, and got exact pressure for about 30% of the inspiratory data (for about 50% of the breath_id but not for all times).


[1]: Machine Learning for Mechanical Ventilation Control https://arxiv.org/abs/2102.06779 
[2]: https://github.com/CohenLabPrinceton/pvp pvp/controller/contol_model.py
