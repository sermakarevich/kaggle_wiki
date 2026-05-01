# [0.776] Single model solution

- **Author:** Azat Davletshin
- **Date:** 2017-12-16T14:42:43.430Z
- **Topic ID:** 45850
- **URL:** https://www.kaggle.com/competitions/cdiscount-image-classification-challenge/discussion/45850

**GitHub links found:**
- https://github.com/hujie-frank/SENet

---

I managed to get 0.77603 on Private Set with single model (my final result is 0.77883 - it's an ensemble of two models). Here's what I did:

1) First I finetuned the pre-trained SE-ResNet-50 for about 7 epochs:  
- I took the weights from here: https://github.com/hujie-frank/SENet (I've used Caffe)  
- Finetuned the network for 7 epochs using Nesterov Momemtum SGD (momentum = 0.9, batch_size = 256) with the following training schedule:  
- epochs 1..5: lr = 0.001  
 - epoch 6: lr = 0.0001  
 - epoch 7: lr = 0.00001  
- The input image size was 161x161. I've used random crops + random horizontal flips for augmentation.  
- I've used horizontal flips for test time augmentation. After averaging the pictures of the products I've got 0.7133  
- I tried to finetune network with the exact same protocol, but without random crops (resized images to 161x161 and used only random horizontal flips). It turned out almost 0.01 better than with crops: 0.721. So I decided that I would not use augmentation, except random horizontal flip.  
- I decided to try KNN on top of the features of SE-ResNet-50:  
- I've generated features for the train, test and validation (formula for averaging flip with noflip:   features = l2_normalize(l2_normalize(flip_features) + l2_normalize(noflip_features))). The matrix for the training set weighed about 96 GB and I used numpy.memmap, because all this did not fit in RAM. I saved the Matrix with features on the SSD.  
- For each picture from the test, I found 5 closest (by cosine) pictures from the train for each class. I stored the search result on the HDD via memmap (Matrix size 5270 x N_TEST_IMAGES x 5 - weighed about 300 GB for the test.).  
- Next, I calculated the score of each class for each picture: scores[picture, label] = numpy.power((1 + search_scores[label, picture, :]) / 2, 35).sum() (the sum of the scores from 5 closest pictures). The formula was tuned on validation.  
- For each image, I stored scores from the top10 classes (ie equated the scores of other classes to 0). Score of the product was the sum of scores of pictures. After these manipulations I've got 0.752 on LB. Thus KNN worked at 0.03 better than softmax.  
2) I decided to use SE-ResNet-101 for the final model (I had to convert weights to PyTorch, because Caffe consumes too much memory).  
- Finetuned the network for 15 epochs using Nesterov Momemtum (momentum = 0.9, batch_size = 512) with the following training schedule:  
- epochs 1..9: lr = 0.01  
- epochs 10..15: lr = 0.001  
- The size of the input is 161x161. Of the augmentations, only Random Horizontal Flip was used. In addition, I added dropout with p = 0.2 after global average pooling.  
- I've used horizontal flips for test time augmentation. After averaging the pictures of the products I've got 0.746  
- KNN (according to the scheme described above) gave 0.765  
- I tried to average the classifier predictions with KNN. To do this, I multiply the KNN scores by 300 and took the softmax of the top10 classes and summed it with the classifier predictions. This gave 0.776 on Private Set.  
3) For the final ensemble, I recalculated KNN combining the training set with the validation set and averaged the classifier predictions with the SE-ResNet-50. This gave 0.77883.  
P.S My hardware: Intel Core i7 5930k, 2x1080, 64 GB of RAM, 2x512GB SSD, 3TB HDD