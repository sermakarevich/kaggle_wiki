# Structure of our best net (HEDJ)

- **Author:** Tim Hochberg
- **Date:** 2015-09-02T16:54:21.927Z
- **Topic ID:** 16288
- **URL:** https://www.kaggle.com/competitions/grasp-and-lift-eeg-detection/discussion/16288
---

We plan on writing this up next week and the code will be released in a few days, but in the meantime, if anyone is interested in the structure of our best net (0.97088 on the private LB), here's sketch I put together.  It's possible I still have some mistakes in it, so if you see anything odd let me know. And feel free to ask questions, it will help me focus the write up.

The two key sections are the linear pre-filtering at the front and the portion where the data corresponding to recent events skips the final, drastic maxpooling.  Linear elements are not typical in convents in my experience, but using linear elements to filter and downsample the data worked better for us than starting with nonlinear (ReLU) units. 

The drastic maxpooling at the end was used to reduce overfitting, but had the unfortunate side effect of making the temporal location of the signal fuzzy to dense portions of the net.  By bypassing the maxpooling with a few of the most recent time points,  we managed to keep the overfitting fairly low while removing the ambiguity. 

At least that's what I think is going on, it makes a good story, and it did improve our results, but who knows what the net was actually doing internally!

VLReLU stands for "Very Leaky ReLU" (and  ReLU stands for "Rectified Linear Unit" but it's usually written ReLU).  In this case this is a nonlinearity of the form max(0.3*a,a). I think the other terminology is standard, but I'll be happy to explain anything you find ambiguous.

[EDIT] I forgot to mention, that `untied biases` means that each filters has a separate bias parameter for each output location rather having one bias parameter per filter. This makes the filter more expressive at the expense of possibly overfitting. I found that using untied biases on some, but not all of the convolutional layers worked best: using them on all layers led to overfitting.  
 

