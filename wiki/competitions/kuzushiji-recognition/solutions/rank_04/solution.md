# 4th place solution

- **Author:** kolman
- **Date:** 2019-10-29T04:06:55.703Z
- **Topic ID:** 114764
- **URL:** https://www.kaggle.com/competitions/kuzushiji-recognition/discussion/114764

**GitHub links found:**
- https://github.com/linhuifj/kaggle-kuzushiji-recognition

---

Thanks to all for organizers this very interesting competition.
Congratulations to all who finished the competition and to the winners.

Below is an overview of my solution.
code: https://github.com/linhuifj/kaggle-kuzushiji-recognition
method:
character detection -&gt; get lines -&gt; line recognition -&gt; postprocessing

**Detection**
A detector is trained to find all words in the input image. Here [HTC(Hybrid Task Cascade)](http://openaccess.thecvf.com/content_CVPR_2019/html/Chen_Hybrid_Task_Cascade_for_Instance_Segmentation_CVPR_2019_paper.html) is adopted, which is the SOTA two-stage object detection method;

Words are grouped into different lines, using the text line constructing algorithm used by CTPN;

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F237552%2F4d33c3040ac8c4f8fe7835afdd3b0e2a%2Fclipboard.png?generation=1572320037825623&amp;alt=media)

Lines are cropped from the input image for line-wise recognition.
When cropping the lines out, each pixel coordinate of "line top" line(the red line in the image below) is recorded for mapping the predicted positions of each word in the cropped line back to the whole page image.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F237552%2F1b7b1d608c2a649e298d30998eba2ad9%2Fclipboard1.png?generation=1572320223576382&amp;alt=media)

The cropped line images are all non-slant as shown below.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F237552%2F1ac013f6a815931f68b3bb546ea01c2e%2F100241706_00004_2_l_3.jpg?generation=1572320293387444&amp;alt=media)

**Recognition**
The lines extracted from the detection stage are resized (and padded) to dimension 32x800, and fed into a line recognition model.
We take the CRNN model for line recognition.  For each line, the model has 200 outputs. 
We trained a six-gram language model by KENLM, and use beam-search to decode the CTC output of the model. 
The position of each character is calculated by taking account of the coordinate of each line in the original image and the output of CTC.

**Post-processing**
We binarize each image to get the stroke of the words. For each center point calculated by the recognition stage, we find the nearest stroke and set the center point to the coordinate of the found position. This is called "center point adjustment".

Because our lines may overlap and generate duplicate results, we use another script to remove the duplicate outputs.

**Interesting Findings**
1. Position Accuracy
Use multitask training by adding attention loss will increase the position accuracy of the CTC output. Refer to "JOINT CTC-ATTENTION BASED END TO-END SPEECH RECOGNITION USING MULTI-TASK LEARNING" for model architecture. We found that the output of CTC has a smaller edit distance while the output of attention has higher line accuracy, but smaller edit distance is better for this task.
We cannot use more than 2 layers of LSTM or the position of the result will drift and become inaccurate.

2. Data augmentation
Data augmentation is very important for line recognition model. We use 
CLAHE, Solarize, RandomBrightness, RandomContrast, random scale, random distort for data augmentation. 
The augmentated lines are shown as follows:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F237552%2F4e574bbe1ef4b87e335569def9c6383a%2Faug0.jpg?generation=1572325026371505&amp;alt=media)

 ![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F237552%2Fc9698008de3141dd211e902e3dba3a9e%2Faug1.jpg?generation=1572325076407727&amp;alt=media)

3. Regularization
Dropout is added between the last layer of cnn and the first layer of lstm.
Cutout is also used. The model overfits and oscillates in performance so early stopping is also very important.

4. Language model 
Language Model can make a slight improvement in the final score. 

5. Model ensemble
We do not use model ensemble.

**Logs of score**
| method | public leaderboard score |
| --- | --- |
|  baseline (no dropout, no data augmentation) |  0.846 |
| vgg + ctc + lstm,  + data augmentation, no language model, no dropout| 0.877|
| resnet + ctc | 0.885 |
| + dropout | 0.905 | 
| + adjust center | 0.915|
| + lstm + attention | 0.925 |
| + language model | 0.928|
| sgd finetune | 0.932|
| + cutout | 0.935|
| remove duplicate| 0.938|

**Hardware**
For detection network, we use 8xm40 for 5 days, and for recognition network, we use 8x2080ti to train for one week. 