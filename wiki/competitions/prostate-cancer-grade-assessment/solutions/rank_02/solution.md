# Part of 2nd place solution (only kaggle/colab TPU were used) 

- **Author:** Tsai29
- **Date:** 2020-07-23T13:48:39.620Z
- **Topic ID:** 169303
- **URL:** https://www.kaggle.com/competitions/prostate-cancer-grade-assessment/discussion/169303
---

First of all, I want to thank kaggle and the organizers for hosting such interesting competition.
And I want to thank my teammates, they really did a great job during the competition. 
Since I don't have my own machine, so I only trained my model on kaggle/colab TPU. But in fact, TPU is pretty enough to get 0.92+ private score. I think the most important part of my single model is the loss function, by using separated losses for each data center can handle the label noise of radboud quite well.
<br>

## strategy
There are two main challenges of this competition, and these challenges already mentioned in the overview of this competition. <br>
1. Huge image size
2. noisy data

**Challenge 1** <br>
I followed what @lafoss shared and add some simple preprocessing to get the proper training images. (Thanks a lot @lafoss) <br>

**Challenge 2** <br>
For the challenge 2, I think there are some clues we could found in the documents shared by host and some topics in discussion section. <br>

a. The radboud data is more noisy than karolinska <br>
b. The qwk of radboud training data is around ~0.85, which is judged by human <br>
c. @lafoss got his 0.9lb on low radboud cv but high karolinska cv <br>

So in my point of view, we shouldn't have radboud cv too high, since this might be some overfitting signals of your model. And the reasonable cv of radboud should keep in 0.84~0.86, since the statement b above. At the beginning, I also can't find any pattern between cv and LB. So I used logcoah loss on both center of data, which is the loss function relativly noise robust than MSE . And after I saw the individual cv of @lafoss's, I realized that I should use some methods to limit the model to learn too much about radboud data and learn more about karolinska data. So I used huber loss(which was suggested by my good teammate @rguo97)  with delta 1 on radboud instances and MSE on karolinska instances. This did keep my radboud cv won't over 0.86 and the cv of karolinska did increased. And this was the time I got my 0.903LB, at the 15 days before the competition end. Well, this also related to what split your folding is, but I think this is the small pattern I thought is right about cv and lb relation. <br>
But of course, this isn't enough for getting 2nd place on private board, I think the main reason we got the 2nd place is because all our model have quite nice single model result, and the diversity of our ensemble model bring us to stable LB/PB relation.

## Data prepare/preprocessing:
I also turned the slides image into tiles, but instead of using MIL method, I glued the tiles into a big image. The tile size is 128x128 and total 144 tiles will be extract from a slide image. Then I glued the 144 tiles into a big image, which means I turned a slide into 1536x1536 image. But before gluing the image, I will get the foreground of each tile and resize back to 128x128. In the end, I wrote every glued images into tfrecord format after I encoded them in jpeg format.

## Data augmentation
1. H&amp;E color jitter (0.25 random prob)
2. Random contrast/brightness (0.25 random prob)
3. Random saturation (0.15 random prob)
4. Image transpose (0.5 random prob)
5. Random H/V flip
6. Shift(50pixels)/Rotate(10degrees)/Scale(0.05) (0.25 random prob)
<br>

## Model
Efficientnet b3 + GeM + 0.3 dropout + 128 units dense layer + 1 unit dense layer(regression head)
<br>

## Loss function
MSE loss on karolinska data
Huber loss with delta 1 on radboud data

## Training
One cycle cosine annealing with initial learning rate 5e-4 and minimum learning rate 5e-6, and train for 40 epochs. Also I saved the checkpoint for radboud and karolinska separately, so sometimes I got two best checkpoints on radboud and karolinska ceneter. And I normally used best checkpoint of karolinska only in inference.

## Single model score
0.905 qwk cv on karolinska/0.853 qwk cv on radboud/0.891 qwk overall cv <br>
0.903 qwk on LB/0.927 qwk on PB

## Final models
Please refer this topic for our ensemble model
https://www.kaggle.com/c/prostate-cancer-grade-assessment/discussion/169108


-----------------------------
Here is the training notebook of my model.
https://www.kaggle.com/xiejialun/my-part-of-2nd-place-solution-tpu/notebook