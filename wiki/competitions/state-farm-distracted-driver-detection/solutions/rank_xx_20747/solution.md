# Simple LB 0.23800 solution (Keras + VGG_16 pretrained)

- **Author:** Jiao Dong
- **Date:** 2016-05-05T22:05:32.663Z
- **Topic ID:** 20747
- **URL:** https://www.kaggle.com/competitions/state-farm-distracted-driver-detection/discussion/20747

**GitHub links found:**
- https://github.com/fchollet/keras
- https://github.com/KaimingHe/deep-residual-networks

---

I have attached the original python code that got 0.23800 loss score,  using 8 folds with 15 epochs. (sorry im not quite sure how to upload scripts in kaggle)

I call it "simple solution" since there's few things I tried that actually worked well, and in this script there're only a few changes made base on the original. So, there's still big room for improvement.

Feel free to ask if you have any questions !

The code is based on ZFTurbo's thread
[Keras Sample Code][1]


For a school machine learning project with limited time for implementation, starter scripts and discussions in this forum saved tremendous amount of time for me to experiment more models / ideas, so thank you, and here's my own two cents for the community. 

All my experiments were executed on my school's server with Tesla K40c GPU, average time of training and testing as I can recall...... ~1760s for training per epoch, ~2200s for testing each model. So the loss 0.23800 script with 8 folds and 15 epochs took approximately 8 * 15 * 1760 + 8 * 2200 (secs) ~=  63.5 (hrs)

Some experience I gained from my experiments:

 - Pre-trained model
    - In Keras, there are many pre-trained models available online, like [VGG-16][2] and [VGG-19][3]. In Caffe there're also  [ResNet-50,101,152 by Kaiming He, MSRA][4]. For ResNet I haven't found pre-trained models directly compatible with Keras, also keep in mind I have read about posts oberserving a loss of accuracy if you convert a caffe model file to keras.
 
    - Pre-trained models are trained on ImageNet, so the normalization for pictures is a bit different; you only need to subtract the mean pixel value for each of RGB channel of a picture, instead of dividing every pixel value by 255.
    - When load a pre-trained model, my advice is to keep the original input image and layer structure exactly the same, so in my script it uses colored 224x224 image. You can then manipulate layers as you want, like a straight-forward way of using pre-trained model for this problem is very simple, setup your model with exactly the same structure, load weights, then pop the last later of Dense(1000) since we only need to classify 10 classes, and add a Dense(10) layer to it.
   - From my experience messing with pre-trained models, I recommend using Keras for fast-prototyping to test your ideas; however for fine-tuning and customization [Caffe][5] would be a better choice, it is highly popular in academic research, most ImageNet models uses Caffe with their pre-trained model released to public, functionalities like setting up layer-specific features as well as training time. (My VGG_16 took about 3 days, my teammates ResNet-50 on Caffe finished execution overnight)
   - Fine-tuning pre-trained model usually would take hours, days, even weeks, if you want your model to converge to reasonable loss for submission, training "quick and dirty" models probably will not work very well.

 - During Training

   - Learning rate is critical for convergence, since it is your step size during forward-backward propagation in neural network. The first experiment of mine using pre-trained model I set my initial learning rate to 0.1, the next morning when it finished executing,  final loss on LB is 21+....... A rule of thumb, keep looking at the first ~1000 to ~5000 images in your first epoch. You should have a high training loss (~4 to 5) in the beginning with validation accuracy of ~0.1, but it should decrease **VERY QUICKLY** within the first couple hundred pictures, otherwise it is pretty much pointless to keep running your model and you should change your learning rate. In my script I tried couple times and found 0.001 works pretty well, but you can definitely find better and more accurate initial learning rates.

   - Since there's noise in training data, we should choose the right epochs that converge to a good model without overfitting. I found that during cross validation, keep an eye on your validation loss of between each epoch gave you valuable information about your training process. If you have a good number of epochs and learning rate, as your training goes to deeper epochs you should see **a trend of decreasing validation loss with minor fluctuation**. Refer to the pictures I have attached to see what you should expect with different epochs. The best validation loss I got is consistently less than 0.01, but since it's near deadline I didn't try to go any deeper or train with higher number of folds. 
![# of epochs is too small][6]
![Much better # of epochs, keep an eye on the trend of validation loss][7]
![Trend][8]

 - Some other small changes I made

   - Before loading training data into memory I generated a permutation that shuffles the order of training images / labels that preserves their 1-1 mapping relation, and I shuffle training data between each epoch to keep it as random as possible. I didn't experiment extensively about the idea of cross validation based on drivers so I can't say how it would work, but I think it makes more sense since in testing you are only given a picture without knowing who that person is; thus in training phase you should avoid fitting your model and do cross validation aware of particular driver as well. There might be a smart way to make use of driver ids given in training data, but I haven't figured out or tried yet.

   - I use a bigger batch size whenever possible. The server I used ran out of memory when I tried 128 so I settled with 64. But as much as I know about batch normalization, having larger batch size in training makes more sense to me.
   - Keras works with Theano and TensorFlow backend. The server I used have two Tesla K40c GPU but by default Theano would only use one of them, the TensorFlow automatically use both. After spending couple hours dealing with the zero padding bug in TensorFlow , I successfully changed the backend and observed it took more than twice as much time to train an epoch in TensorFlow - 2 GPU compare to Theano - 1 GPU ..... a sad story ....... Later I figured in case of multiple folds, you can let each GPU ran a process that trains same model but saves the model file with different names, and later run the test_and_submit with all the model files you generated to make use of multiple GPUs.
   - I tried using [darknet][9] to perform localization to crop the region that only includes driver. (You got to change their C-library a little bit to save the cropped image instead of just drawing squares on them) The initiative is for a lot of pictures you can see another person in the back-seat and I am afraid it might mislead our model a little bit, like "if you see that person in back seat, then....." However with very primitive implementation of cropping and do training / testing with cropped image, it did not work very well. Mostly because after looking through our cropped images many of them became off-centered and few images were even cropped terribly with only part of driver's body, thus introduced more variance in our data. But I still think it's an interesting idea, you got to ensure the quality of localized / cropped images.


  [1]: https://www.kaggle.com/c/state-farm-distracted-driver-detection/forums/t/19971/simple-solution-keras
  [2]: https://gist.github.com/baraldilorenzo/07d7802847aaad0a35d3
  [3]: https://gist.github.com/baraldilorenzo/8d096f48a1be4a2d660d
  [4]: https://github.com/KaimingHe/deep-residual-networks
  [5]: http://caffe.berkeleyvision.org/
  [6]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/4196/3.JPG
  [7]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/4197/6.JPG
  [8]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/4199/NumberofEpoch.png
  [9]: http://pjreddie.com/darknet/yolo/