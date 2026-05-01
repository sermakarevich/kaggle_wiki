# share my NN solution.

- **Author:** Liu Jilong
- **Date:** 2018-06-28T09:31:35.147Z
- **Topic ID:** 59917
- **URL:** https://www.kaggle.com/competitions/avito-demand-prediction/discussion/59917

**GitHub links found:**
- https://github.com/peterhurford/kaggle-avito_demand

---

In the best single model thread, I shared some result of my NN model. The final LB is around 0.2180. It is not superior as the #1 team's model, but I'm glad to share my solution and wish it would help anyone.

Here is my NN architecture:
![NN architecture][1]


  [1]: http://tuchang-1253208593.costj.myqcloud.com/NN%20architecture%20%281%29.png


Some notes in the architecture:

1. No fancy part at all, text sub model meanly comes from Toxic comment competitions, image sub model is serval Conv2d layers.
1. `user_id` is removed from category feature, due to too much cardinality
2. It's especially prone to overfit, so i add BN before nearly every Dense.
3. I tried public fasttext and custom trained fasttext embedding, both not work well. cbow word2vec helps a lot
4. CNN and RNN both help text model. Attention helps.

I use this main architecture without image sub-model  from the first day. The boosting between model with image and no image is about `0.0005`. Other boosting come from small changes in architecture, like add one more FC layer, change the dropout rate, use large `rnn_size` and `cnn_filters`.


Something tried but not work:

1. average of head K word's embedding. This should help by intuition, but it turns not work.
2. CapsNet, CapsNet is slow to train and the result not show a boost.
3. SkipConnection, I tried skip all continous feature to the mean Concatenate layer, but it not improve the performance, maybe need more practice. 


How I process the image pixels:
The competition provides 1.5M images, this makes long image loading time and high memory pressure. I tried keras `fit_generator` but `fit_generator` works worse then `fit`. 

My approach is sample: pre-load the image and resize to shape `64*64`, and save all the resized image in a numpy array. the shape of numpy array should be `num_image*64*64*3`. What's more: set `dtype=uint8` is key to save memory. Then the total memory of the train image should be around 20G. For me it's suitable for train.


Thanks for all my teammates.

I am glad for the first place except gold teams.