# [ my ensemble solution  ]

- **Author:** hengck23
- **Date:** 2017-12-14T23:55:10.680Z
- **Topic ID:** 45709
- **URL:** https://www.kaggle.com/competitions/cdiscount-image-classification-challenge/discussion/45709
---

**Updated! please refer to the ppt and xls in the attachment for full details.**

---

I present my solution , which is part of team "Convoluted predictions". I submitted an ensemble  of 6 models (combine.0, combine.1, combine.2 combine.5, combine.5-max, combine.5-mix). This ensemble has LB=0.787.


There is one model that is discarded and not used (combine.4, single base network), but nevertheless gives good results.

Credits go to my teammate @Miha Skalic who discover the fast way to train the model in 2 stages. By training on the extracted features, it is much more faster and accurate!


.


First, I introduce combine.2. It uses gated scaling in the combination network fcnet3.


 ![enter image description here][1]

 ![enter image description here][2]

How to train fcnet3:

 1.  Train the base networks (se-resent101 and xception) image wise.
 2. Extract the features for each train image  and store in disk (quantised to np.uint8 and store as memmap)
 3. train fcnet3 product wise.

Tricks in training:

1.  for base networks , use dropout and use augmentation=small shift, scale, rotation + flip + rotate90,180,270. Batch_size = 512 to 768, num_epoches =  about 20. SDG/learning rate=0.01,0.001,0.0001 (manually tuned)

       time to train (4x1080Ti) = 5 days per base networks


2.  for fcnet3, use dropout and i only use augmentation=flip (due to lack of space in my SSD drive). Batch_size = 4096, num_epoches = about 100.SDG/learning rate=0.01,0.001,0.0001 (manually tuned)

       time to train (4x1080Ti) = 1.5 days  



---
Other variants (to be updated)

a. other base network

I make combine.0 and combine.1 as shown below. These differs in dropout probability. Initially, i intended to use only one of them in final submission. But surprisingly, using both of them is better than using one. (you note that these are exact same models that i post in another post:  https://www.kaggle.com/c/cdiscount-image-classification-challenge/discussion/41021) . With my gated Fcnet3, you can use low performance base network in the range of LB=0.69 to 0.71.


 ![enter image description here][4]

 ![enter image description here][5]

 ![enter image description here][8]
 (loss curve for combine.1)

---

b. fcnet1  : max to replace scaling




c. fcnet0 : fcnet1   + mixup augmentation

   ![enter image description here][6]
   ![enter image description here][7]


  [1]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8063/c2.png
  [2]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8064/fcnet3.png
  [3]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8065/fcnet3_curve.png
  [4]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8069/combine.0.png
  [5]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8070/combine.1.png
  [6]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8124/graph3.png
  [7]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8125/graph2.png
  [8]: https://kaggle2.blob.core.windows.net/forum-message-attachments/257777/8126/graph1.png


