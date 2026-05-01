# Sharing my approach

- **Author:** Young
- **Date:** 2018-01-01T17:24:58.277Z
- **Topic ID:** 46688
- **URL:** https://www.kaggle.com/competitions/sp-society-camera-model-identification/discussion/46688
---

I just tried to fine-tune the Resnet50 model. I used 8 GPUS  and the batch size is 25. I fine-tuned the model using all the training data for 10000 iters. The model finetued for 7500 iters achieves the best LB now. In the prototxt, I set the crop_size 224.  I convert the tif files to jpg files for testing. 
I think this approach is simple. You can have a try.
If you have any advice, please tell me. Thanks!