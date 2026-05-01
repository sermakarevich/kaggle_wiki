# 7th Place - Metric is like AUC

- **Author:** Chris Deotte
- **Date:** 2021-03-31T03:57:51.310Z
- **Topic ID:** 229637
- **URL:** https://www.kaggle.com/competitions/vinbigdata-chest-xray-abnormalities-detection/discussion/229637
---

I would like to thank my teammates @matthieuplante @seb6084 for inviting me onto their team. I have been wanting to learn more about object detection and my teammates were the perfect teachers. 

When i joined them 1 week ago, they already had full pipelines to train VFNet, YoloV5, EfficientDet4 and more! Together we tuned the models, built some classifier models, and ensembled everything using weighted box fusion and Bayesian statistics!

# Trust Your CV - mAP 0.488
Our final solution was an ensemble of three object detection models:
* VFNet on 1024x1024, infer 800x800 - CV mAP 0.463, Public LB 0.287, **Private LB 0.289**
* Yolov5 on 1024x1024, infer 768x768 - CV mAP 0.464, Public LB 0.268, **Private LB 0.290**
* EfficientDet4 on 1024x1024, infer 1024x1024 - CV 0.460, Public LB 0.237, **Private LB 0.282**

and three 15 class classifiers, i.e. 15 binary outs, with ensemble "no finding" **CV AUC 0.9934**:
* EfficientNet B4 on 512x512 - CV on finding/no finding output, AUC 0.990
* EfficientNet B4 on 768x768 - CV on finding/no finding, AUC 0.991
* DenseNet201 on 768x768 - CV on finding/no finding, AUC 0.991

All decisions on how to ensemble folds and models. And how to combine object detection models with classifier models were determined via local validation.

With ensemble, we achieved a validation score of **0.488 mAP, public LB 0.272, and private LB 0.296**. To simulate the test set with our validation set, we randomly only kept one doctor's predictions per class per image otherwise validation would not be like LB scoring.

# Competition Metric is like AUC
For a given class, every bbox confidence score you predict needs to be ordered from most likely to least likely. Just like AUC metric. This is not per image, this is per CSV file for each class. If you predict a total of 30,000 bbox for class 0, then all 30,000 bbox confidence scores need to be correctly ordered from most likely to be class 0 to least likely to be class 0. 

# Bbox Confidence Score Order is Important
By simply adjusting the confidence scores of your bbox and not changing their xmin, xmax, ymin, ymax you can increase your CV and LB score! In the following example, the entire plot is 1 class, each dot is 1 bbox and the numbers are confidence scores. If the confidence score for bbox D and G are changed then the mAP for this class increases by +0.12 !! Therefore it is important to calibrate bbox probabilities.
## Order 1
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Feb-2022/map1.png)
## Order 2
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Feb-2022/map2.png)

# No Penalty For Adding More Bbox
If you add new bbox with confidence score less than the lowest confidence score for all of that class in your entire CSV file, then your CV LB can only increase, it cannot decrease! Therefore instead of removing bbox it is better to calibrate probabilities, i.e. lower probability for unlikely bbox.
![](https://raw.githubusercontent.com/cdeotte/Kaggle_Images/main/Feb-2022/map3.png)

# Calibrated Confidence Scores
The most effective way to train an object detection model is to remove all the images without any bbox. After doing this, your object detection model will predict a confidence score equal to 
$$ \text{confidence score} = \text{prob}(class \text{ given } finding = \text{True})$$
Therefore to get the calibrated probability, i.e correct confidence score for classes 0 thru 13, you must use conditional probability rule and multiply by `prob(finding) = 1 - prob(no finding)`. So we use our classifier and the formula
$$ \text{confidence score} = \text{prob}(class \text{ given }finding = \text{True}) * \text{prob}(finding =\text{True}) $$
The first prob comes from object detection model and the second prob comes from classifier model ensemble. Using CV we discovered you can improve mAP metric with a 15 class classifier and the following formula:
$$ \text{score} = base * \text{prob}(class)^{0.1} * \text{prob}(finding)^{0.1} $$
where `base = prob(class given finding = True)` that comes from your object detection model. And `prob(class)` is the probability that specific class is present on image from classifier model. And `prob(finding)` is the probability that image has a finding from classifier model.

# Add Class 14, finding/ no finding
There is nothing fancy about adding predictions for class 14. For each image just add the string `14 PR 0 0 1 1` where `PR = prob(no finding)` from your classifier. If your classifier is perfect, then you will score full `mAP = 1.0` for class 14. Most classifiers have CV AUC 0.99+, so most teams will maximize this class mAP
