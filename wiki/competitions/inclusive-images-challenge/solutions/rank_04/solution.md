# 4th place solution and code

- **Author:** Azat Davletshin
- **Date:** 2018-11-25T20:14:30.867Z
- **Topic ID:** 72651
- **URL:** https://www.kaggle.com/competitions/inclusive-images-challenge/discussion/72651

**GitHub links found:**
- https://github.com/azat-d/inclusive-images-challenge

---

# Summary
My solution consists of a single model (SE-ResNet-101), which I first trained on the Open Images Training Set using human generated labels, and then finetuned on 1,000 images from the stage 1 test set using provided tuning labels. Finetuning was very important since distributions of training and testing labels are very different. For training, I came up with a new loss function MultiLabelSoftmaxWithCrossEntropyLoss, which is easier to optimize than the classic SigmoidWithCrossEntropyLoss. Also, I used random crops and horizontal flips for training data augmentation. To enhance the result, I applied ten crops for test-time augmentation and tuned (using stage 1 leaderboard scores) the following parameters: global threshold, minimum and maximum number of predictions per image.  
# Model And Code
You can use my [code][1] to reproduce the result.
# Detailed Description
Here's what I did:  

- Firstly, I trained the SE-ResNet-101 from scratch on the Open Images Training Set using human generated labels (I used 1% of training images for validation).   
 - I used all 18k labels instead of 7k labels listed in the classes_trainable.csv  
 - I trained the network for 25 epochs using Nesterov Momentum SGD (momentum=0.9, batch_size=32) with the following training schedule:  
  - epochs 1..10: lr = 0.01  
  - epochs 10..20 lr=0.001  
  - epochs 20..25 lr=0.0001  
 - The input image size was 224x224. I used random crops + random horizontal flips for augmentation.  
 - I came up with the following loss function, which is generalization of the softmax with cross-entropy loss to the case of multiple labels per sample  
<pre><code>class MultiLabelSoftmaxWithCrossEntropyLoss(nn.Module):
   def __init__(self):
       super(MultiLabelSoftmaxWithCrossEntropyLoss, self).__init__()
       self.criterion = nn.CrossEntropyLoss(size_average=False)

   def forward(self, predictions, labels):
       assert len(predictions) == len(labels)
       n_classes = predictions.shape[1]

       all_classes = np.arange(n_classes, dtype=np.int64)
       zero_label = torch.tensor([0]).to(predictions.device)

       loss = 0
       denominator = 0
       for prediction, positives in zip(predictions, labels):
           negatives = np.setdiff1d(all_classes, positives, assume_unique=True)
           negatives_tensor = torch.tensor(negatives).to(predictions.device)
           positives_tensor = torch.tensor(positives).to(predictions.device).unsqueeze(dim=1)

           for positive in positives_tensor:
               indices = torch.cat((positive, negatives_tensor))
               loss = loss + self.criterion(prediction[indices].unsqueeze(dim=0), zero_label)
               denominator += 1

       loss /= denominator

       return loss</code></pre>  
- Secondly, I finetuned the network for 80 epochs on the Stage 1 Tuning Set using the same optimizer and loss function with the fixed learning rate 0.0001.  
- Finally, I did the following to improve the model:  
 - I used ten crops for test-time augmentation. (+0.005)  
 - I tuned the global threshold for predictions using leaderboard scores  
 - I set the minimum and maximum number of predictions per image to be 2 and 5, respectively. (+0.02)  

For predictions, I used the following function (top_k was set to 150):  
<pre><code>def predict(classifier, x, top_k):
   input_shape = x.shape
   if len(input_shape) == 5:
       # Test-time augmentation
       x = x.view(-1, input_shape[2], input_shape[3], input_shape[4])
       predictions = classifier(x)
       predictions = predictions.view(input_shape[0], input_shape[1], -1).mean(dim=1)
   else:
       predictions = classifier(x)

   scores, labels = predictions.sort(dim=1, descending=True)

   pred_scores = np.zeros(shape=(len(scores), top_k), dtype=np.float32)
   pred_labels = labels[:, :top_k].cpu().numpy()

   for i in range(top_k):
       i_scores = torch.cat((scores[:, i:i + 1], scores[:, top_k:]), dim=1)
       pred_scores[:, i] = F.softmax(i_scores, dim=1)[:, 0].cpu().numpy()

   return pred_scores, pred_labels</code></pre>  
# Simple Model 
The private leaderboard score of the final model without test-time augmentation is 0.32601, which gives me exactly the same place in this competition.
# Model Execution Time
My hardware: Intel Core i7 5930k, 2x1080, 64 GB of RAM, 2x512GB SSD, 3TB HDD. I used only 1x1080 for this challenge. It takes approximately 10 days to train the model. The generation of predictions for the second stage takes about an hour and a half. The simple model (without test-time augmentations) is 10 times faster.  

  [1]: https://github.com/azat-d/inclusive-images-challenge