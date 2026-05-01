# 2nd Place Removed Solution -QH Team 

- **Author:** Shengtao Xiao
- **Date:** 2020-06-14T13:51:31.367Z
- **Topic ID:** 158506
- **URL:** https://www.kaggle.com/competitions/deepfake-detection-challenge/discussion/158506
---

Interested in this task and of course also greatly attracted by the prize, we (five newbie kagglers) formed QH-Team. We are friends and all have computer vision backgrounds. This competition is very different from what we have faced in many other computer vision tasks. Many tricks were tried but proven to be not working on the public leaderboard (not sure if they work on the private leaderboard). Indeed, most of our time was spent in handling overfitting of the offline validation set. We struggled a lot to maintain our competency (Rank 4th~47th) in the public leaderboard throughout the entire competition period. 

It was a great surprise to us that we were ranked 2nd place (Private Leaderboard Scores:  0.42490&amp; 0.44431, Public Leaderboard Score: 0.29421) when the private leaderboard was released. We felt that the days and nights spent were well rewarded. Unfortunately, both results were removed due to the usage of faceforensic++ data even though this dataset can be accessed by all participants (we later confirmed this with dataset owners). We didn’t realize that this would be an issue during the competition. The rules are complicated to new Kagglers and we believe it would be much clearer to state that no external data is allowed for this competition at the very beginning. We are deeply disappointed by the final decision that both our scores are removed from the leaderboards. This simply erased all our efforts devoted to this competition. 

We would still like to thank Facebook and Kaggle for organizing this event. This competition draws huge attention from both industry and academia, it will definitely boost the development of deepfake detection techniques to fight against the fake videos. Here, we would like to present our solution to the people who are interested in this task. Hope it will inspire you if you are working in the related field. 

Meisong Zheng, Chuanrui Hu, Walton Tao Wang, Wenju Huang, Shengtao Xiao
QH Team

--------------------------------------------------------------------------------------------------
# 1. Experiments
SGD optimizer with an initial learning rate of 0.01 and  x0.1 at epoch 2,6,10,14,17 is used to train our model. We used FocalLoss here. It took 10~20 hours to train a single model with 2 P40 GPUs. PyTorch was used during the training process.  (During fine-tuning process learning rate of 0.001 and  x0.1 at epoch 3,6,10,13,18 is used to tune our model)

## 1.1. Baseline Single Model

a) IR-SE-50[1-3] (a 50 layer IR-SE model with the similar structure as IR-SE-152 ) was trained with Part-22 as validation set and the rest parts as training set. Its LB score was 0.51639 with 30 frames used per video. 


b) We changed the backbone to a deeper CNN structure IR-SE-152. This boosted our performance to 0.436 from 0.51639.


c) Removing the noisy cases with mask filtering,  IR-SE-152’s loss was further reduced to 0.40.


d) Random cropping was revised a bit to introduce more perturbations during the training process.  BoundingBox X 1.3 -&gt; resize to 291x291-&gt; random cropping to 224x224. Center cropping was then used during inference. Our single model’s performance was improved to 0.376.


e) We found that RA-92[4] behaves better than IR-SE-152 on various tasks and it has a smaller model size(190MB vs. 223MB). We changed our single model to RA-92 and got a new high score of 0.362.  


f) We tried various powerful backbones but got little progress. 


g) We realized that using Part-22 as validation may hardly reflect the true performance of our model when tested online. This is mainly because many models from Part-22 also appear in other folders.  There are many suggestions about splitting training/validation sets from comments of experienced Kagglers and we then decided to use 20% of the folders as the validation set to prevent overfitting. Part0-9 were selected as the offline validation set. Our single RA-92 model loss was further reduced to 0.342. (We also tried many other combinations, Part0-9 gave us the best Public LB performance)


h) To solve the multi-face issues, face tracking(see details in 4.3) was introduced during the inference process. More faces per video(120 frames uniformly extracted from 30th~270th frames) were also used for prediction. Our single model score was then improved to 0.331.


i) We further fine-tuned the 0.331 single model with additional training data from Part5~9 (Part5~9 were offline validation set earlier) and FF++[7].  Random erasing[8] was used when we fine-tuned the model. In the end, we further reduced the LB loss to  0.323 (The best single model and used for final submission). 
 ![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2F2ec5ee874012a6e00423e43913e6e6f0%2FRE.jpg?generation=1592141564255571&amp;alt=media)


j) We tried sphere and water augmentation from DALI with a probe of 0.2 in the training process. This led to about 0.01 loss reduction on certain models.  
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2Fc1250ded525f812f1190462ecf141334%2Fwater_effect.png?generation=1592141734353937&amp;alt=media)


k) We implemented a multi-cropping strategy during inference. It showed some performance enhancement. This trick was not used in the final submissions due to the inference time restriction. Using additional frames from video is more cost-effective and can also improve the performance.


##1.2.  Model Ensembling

###1.2.1 Diversity of network structures and training data

How to effectively aggregate features of various models is important in our final submission. We had attempted to combine a few models 1) different models trained with identical data, 2) same models trained with different data, and 3) different models trained with slightly different data. The third one outperformed the rest and was used in the final submission.


a): We trained RA-92、IR-SE-152 and SE-RESNEXT101-32x8d [5] with Part0~49 (except Part22 which was used for validation). Merging these three models  led to  0.025 performance enhancement from the best single model.
| Model train with Part0-49(excluding Part22) | Public LB score | Ensembling Result |
| --- | --- | --- |
|RA-92 <br> IR-SE-152  <br>SE-RENEXT101-32x8d| 0.36528<br>0.37623<br>0.38449|<br>0.34058|

b): We trained three RA-92 models with different training data. Ensembling of these models led to negligible performance enhancement. 
| Validation data(the rest as train data) | Public LB score | Ensembling Result |
| --- | --- | --- |
|Part0~9 <br> Part20~29  <br>Part30~39| 0.33166<br>0.3504<br>0.34027|<br>0.33145|

c): We used RA-92, IR-SE-152 and SE_RESNEXT101_32x8d (trained with different fake data sampled from Part10-49).  In this case, model and data diversities were all preserved. It reached our best LB score. These models were then ensembled and submitted. 
| Model train with Part0-49(excluding Part22) | Public LB score | Ensembling Result |
| --- | --- | --- |
|RA-92 <br> IR-SE-152  <br>SE_RESNEXT101_32x8dV2| 0.323<br>0.321<br>0.34 (estimated)|<br>0.294|

- Remark: The SE_RESNEXT101_32x8dV2 model was trained the last day, and we didn’t have time to submit it alone, but it behaves better offline than a 0.351 model.  

###1.2.2 Model Ensembling Method

Our final submission(0.294@LB) aggregates results of three models (0.32~0.34@LB in Table 4-2 ) in a frame-by-frame manner. The score of face from a typical frame is determined as below:

            frame_face_score = average( 2 largest scores); if 2 scores &gt;= 0.5
            frame_face_score = average( 2 smallest scores ); if 2 scores &lt; 0.5

The above strategy was adopted as it showed strong robustness compared with other model ensembling techniques.  The conclusion was drawn when we experimented on 4 models RA-92, IR-SE-152, EfficientNet-B7 and SE-ResNext101_32x8d with LB scores around 0.37~0.39.  Offline and online results of ensembled models are shown in Table 4-2. (These are intermediate results only as the models haven’t reached their best performance at the moment when we tried model ensembling)

|  |CV-RAW|CV-C40|CV-RES4|LB|
| --- | --- |--- |--- |--- |
|  V1-Eff |0.139|  0.333|  0.576|  0.343|
|V1-SE| 0.156 | 0.318 | 0.516 |  0.34058|
|V2| 0.136 | 0.335 | 0.621 | 0.391 |
|V3| 0.148 | 0.347 | 0.549 | Not submitted |

- Results of model ensembling on raw, c40 compression and ¼ resolution validation set of part0~9. 
- V1-Eff: Final ensembling strategy with (RA-92, IR-SE-152, EfficientNet-B7)；
- V1-SE: Final ensembling strategy with (SE-RESNEXT101_32x8d, RA-92, IR-SE-152)；
- V2: max( scores); if 2 scores &gt;= 0.5;min( scores ); if 2 scores &lt; 0.5；
- V3: max(scores) if all scores &gt;0.5; min(scores) if all scores &lt;0.5; else average(scores)；

We also tried other ensembling methods, such as simple average. But they were not as good as V1-SE. 

##1.3  Inference

Our inference process is shown as Figure below. It mainly consists of 5 modules.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2Fde6d63cdd7625ceb078548d81c5c4f3a%2Fflow_chart.png?generation=1592141837895073&amp;alt=media)

- VideoCapture: Our framework uniformly extracts 120 frames from 30-th to 270-th frames of every video.


- FaceDetector: Face detection is performed via CenterNet with batchsize of 60 frames. Our framework selects at most 2 faces with top detection confidence if more than 2 faces are detected within a single frame. Faces with low confidence are abandoned. 


- FaceTracker: Face tracking is performed via direct IOU matching between bounding boxes from current and previous frames. Tracking sequences with less than 20 faces are ignored (most likely false detection). 


- FaceClassifier: The system then predicts classification scores of all selected faces with a batch size of 120. Results of three classifiers are ensembled here for each face.   


- PostProcess: The video score is calculated as a weighted average of the frame scores with weights being the detection confidences. If there are multiple tracking sequences in a video, the maximum score is used as the final prediction of the entire video.  


#2.What did not help

- SlowFast: We tried the slowfast[9] network with slow-branch (mainly a 3D-convolutional network).  Even though it can reach comparable offline performance as the image-based 2D convolution method (e.g. RA92), the best LB score is only 0.477. It seems SlowFast  is easily overfitted. We didn’t spend too much time in this direction. 

- Crop152: We had modified a CROP152 model as below. This model requires lots of computing  resources but leads to marginal performance improvement. We didn’t use these models later. 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2Fab002e71ced88c23c98394d5b807c784%2Fcrop152.png?generation=1592141868496743&amp;alt=media)


- Audio Classifier: As audio may also be faked, we trained a CNN-based audio classifier with fake audio clips from the last five folders and all real audios. Melgram is used as input to the network. Validation accuracy on the offline testset is about 0.98. However, the score on LB is only 0.6929 (slightly better than 0.5 prediction). Considering that  there may be very limited fake-audios in the Public Set, we abandoned the audio classifier.  


- Multi-task Learning with Mask Info: Lots of studies have shown that multi-task learning can boost performance of the core task. We designed a multi-task network which can distinguish real/fake samples and categorize the size of swapped areas (e.g. 0: no swapping; 1: 5% changed, 2:5%~20% changed ...). We believed that the auxiliary face area information can guide the CNN model to learn features which are closely related to the manipulated face areas.  Though sounds very attractive, the results showed negligible difference from the original classifier model. 


- Face alignment: We also tried to pre-process the face images with face alignment. However, several submissions showed the scores deteriorate slightly if alignment is used. Facial landmark detection with Dlib also requires extra computational resources and landmark points are inaccurate when the faces are with large poses and under challenging illumination conditions. Considering these facts, we didn’t use face alignment later. Fig. 5-b below shows failure cases of face alignment when the face is under large poses. 
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2F3153a69fa728b2f75a40d68db630684f%2Falignment_failure.png?generation=1592141895213430&amp;alt=media)


- Video-level Data Augmentations: We also tried the following video-level data augmentation methods[6]: re-encode the video as 15FPS,  reduce the resolution of the video to 1/4 of its original size  and increase the compression ratio to generate low quality video. Results are not improved on the public LB when models are trained with these data. These generated samples were therefore not used. 


- Hard Sample Mining: Hard sample mining is widely adopted in many detection and classification tasks. We randomly selected those failure cases from the left-over faces (previously only 400K faces are used from the 1.1million cleaned faces) and added these faces into the fine-tuning process.  However, the score worsens after fine-tuning. 


- LSTM:  We used the convolutional features from the trained image-based deepfake classifier as input to LSTM and tuned the LSTM parameters with features of face sequences. The LSTM hardly outperformed its corresponding image-based classifier on the offline validation set. We didn’t submit it. 


- Distance based method: Triplet and softmax loss were combined to perform metric learning. This, however, didn’t work for us as well.


- Postprocess with Score Clipping and Mapping：Score clipping slightly improved our single model at the early stage of the competition when our LB score was about 0.4. However, it worsened our performance for the ensembled models.  We also tried to map the score such that the threshold cutting point was at 0.5 on the offline validation set. However, the score mapping trick led to very inconsistent results on the Public LB. Therefore, it was not used in the final submission. 


- Data Size and Sampling Methods: Down-sampling of faked faces is better than up-sampling of the real faces. We tried to train our models with more training samples. This worsened our models’ scores. 


- Training with Clusters: Like most of the participants, we also realized the overlapping ID issue. Thus, we attempted to split the dataset by ID clusters and train our model with it. However, the submitted score showed no improvement.


- Training tricks: Frozen/warm up/labelSmoothing deteriorates our training loss for our models.
300x300:  Larger input size leads to more overfitting of our model. They behaved better on CV but worse on LB.  We thus fixed our input size to 224.   

- Reducing Cropping Margin: Hoping the network can learn more features from the facial region, we reduced the cropping margin. Validation accuracy was improved by this method. However, the loss increased to  0.411 from 0.34 on the Public LB.


- Error Level Analysis: We followed ELA[https://fotoforensics.com/tutorial-ela.php] to conduct Error Level Analysis. However, no obvious characteristic of the swapped face was identified. We didn’t try this method further.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-user-content/o/inbox%2F4193778%2Fc37c8285ed977b705aa6a64c4ca7ba96%2Ffailure_cases.png?generation=1592141930858740&amp;alt=media)



#3. Reference
[1] He K, Zhang X, Ren S, et al. Deep residual learning for image recognition[C]. In Proceedings of the IEEE conference on computer vision and pattern recognition. 2016: 770-778.
[2] Hu J, Shen L, Sun G. Squeeze-and-excitation networks[C]. In Proceedings of the IEEE conference on computer vision and pattern recognition. 2018: 7132-7141.
[3] Han D, Kim J, Kim J. Deep pyramidal residual networks[C]. In Proceedings of the IEEE conference on computer vision and pattern recognition. 2017: 5927-5935.
[4] Wang F, Jiang M, Qian C, et al. Residual attention network for image classification[C]. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition. 2017: 3156-3164.
[5] Xie S, Girshick R, Dollár P, et al. Aggregated residual transformations for deep neural networks[C]. In Proceedings of the IEEE conference on computer vision and pattern recognition. 2017: 1492-1500.
[6] Dolhansky B, Howes R, Pflaum B, et al. The Deepfake Detection Challenge (DFDC) Preview Dataset[J]. arXiv preprint arXiv:1910.08854, 2019.
[7] Rossler A, Cozzolino D, Verdoliva L, et al. Faceforensics++: Learning to detect manipulated facial images[C]//Proceedings of the IEEE International Conference on Computer Vision. 2019: 1-11.
[8] Zhong Z, Zheng L, Kang G, et al. Random erasing data augmentation[J]. arXiv preprint arXiv:1708.04896, 2017.
[9] Feichtenhofer C, Fan H, Malik J, et al. Slowfast networks for video recognition[C]. In Proceedings of the IEEE International Conference on Computer Vision. 2019: 6202-6211.

------------------------------------------------------------------------------------------------
###If you feel the above solution is helpful and hope to discuss more offline with us, you may contact Meisong via zhengmeisong@gmail.com