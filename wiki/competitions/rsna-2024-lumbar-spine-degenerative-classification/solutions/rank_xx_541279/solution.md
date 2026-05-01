# Summary of Top Team Solutions

- **Author:** YumeNeko
- **Date:** 2024-10-18T14:09:28.463Z
- **Topic ID:** 541279
- **URL:** https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/541279
---

Thanks to all who participated in the competition.
I learned a lot from the solutions that were made public after the competition. 
I read through the top solutions and compiled my own insights, so I’d like to share them here. If any of these solutions catch your interest, I’ve included links to the original posts, so please check them out and upvote!
Once again, I’d like to express my gratitude to all the participants who shared their solutions.

Note:
Please forgive me if my interpretation may be incorrect. If there are any errors, I would appreciate it if you could let me know in the comments or otherwise.

# Summary of Top Team Solutions
## 1. Approach
- Almost all teams adopted a two-stage pipeline ([1st](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/540091), [2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452), [3rd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539453), etc...)
  - In the 1st stage, they estimated slice indices, keypoints, etc., and cropped the regions of interest at each level based on these estimations.
  - In the 2nd stage, they used the cropped regions as inputs for label classification models to predict severity scores for each level.
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3823496%2Fb7834266579f475e9e5db6d4ace15f41%2F2stage_pipeline_image.jpg?generation=1729260379466636&alt=media)

- By cropping the regions at each level and treating them equally, they effectively increased the data size by a factor of 5 (for NFN and SS, treating the left and right sides equally resulted in a 5x2=10x increase). This seems to have been effective in a competition where the amount of data was somewhat limited.

- On the other hand, a few teams adopted a single-stage pipeline ([7th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539439), [8th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539548)). 
Note: This means they didn’t crop the regions, so the term "single-stage" might be a bit misleading.
  - The single-stage pipeline had the advantage of avoiding errors that occur during the region cropping estimation and being able to consider the overall context of the image. Although it is more challenging, by modeling it well, they were able to achieve accuracy on par with or better than the two-stage pipeline.
  - For example, the [8th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539548) team trained keypoint detection (heatmap prediction) as a subtask, and from the weighted feature map obtained by the heatmap, they classified the classes. Without cropping, they managed to guide the model’s attention to the regions of interest effectively. (Note: There might be a misunderstanding as I haven’t fully decoded the source code.)

## 2. Preprocessing (1st Stage Processing)
#### Slice Index Estimation
- Many top teams implemented the process of estimating slice indices (instance_number) suitable for predicting severity scores from a group of MRI slices using either "a trained slice estimation model" or "rule-based" methods.

- The approach of training a slice estimation model involved using 2D/3D models to output the optimal slice index from the MRI slice volume and estimate the best slice index for each level ([1st](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/540091), [2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452), [4th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539443), etc...).
  - Since some patients have curved spines, causing the optimal slice index to vary by level, this approach was advantageous in addressing such cases.
  - Tasks for this approach included predicting the relative position of the slice index (regression task), predicting the distance of each slice from the ground truth slice (regression task), or classifying whether each slice is the ground truth (classification task).

- The rule-based approach often involved selecting the central slice for SCS and slices at a certain distance from the center for NFN as the optimal slice index ([9th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539690), [11th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539569), etc...).

- Meanwhile, there were also teams that did not estimate slice indices at all ([2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452#3012395), [3rd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539453), [4th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539443), etc...).
  - These teams seemed to implicitly resolve this by inputting multiple slices into the label classification model in the 2nd stage. By training the model with a sufficient number of slices, it is assumed that the model implicitly learned to select the slices most useful for prediction.


#### Keypoint Estimation
- A relatively large number of teams used 2D/2.5D regression models to directly estimate x and y relative coordinates. However, some teams estimated keypoints by outputting heatmaps through a segmentation model ([4th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539443), [9th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539690), etc...) or by using keypoint detectors like CenterNet ([3rd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539453)).
- Additionally, some teams did not prepare an independent keypoint estimation model but instead trained a model that simultaneously outputs both slice indices and keypoints ([5th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539472)).

#### Axial Slice Level Correspondence
- Axial slices correspond to specific levels, but since this correspondence is not explicitly provided, teams needed to estimate the relationships in some way.
- Due to the availability of [helpful notebooks]((https://www.kaggle.com/code/hengck23/ver-1-demo-workflow-2-stage-approach?scriptVersionId=191553260)), most teams aligned Axial slices with Sagittal slices using DICOM metadata and then estimated the corresponding level of each Axial slice based on the keypoints predicted from the Sagittal slices.
- An alternative approach was used by the [2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452#3012803) team, which utilized the alignment information as supplementary data while also training a model to predict which level each Axial slice belonged to.

#### Level Region Cropping
- Most teams determined the cropping range for each level based on the coordinates obtained from keypoint estimation.
  - Many teams used fixed values to set the cropping size based on the estimated coordinates, but some teams dynamically determined the size using the distance between keypoints of adjacent levels ([4th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539443), [11th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539569)).
 
- There were also teams that did not use keypoints, but instead employed object detection models like YOLO or SpineNetV2 to directly output the regions of interest (ROIs) ([2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452), [10th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539587)).

## 3. Classification Process (2nd Stage Processing)
#### Architecture
- A common point among top teams was the use of Multiple Instance Learning (MIL) models that take multiple slices as input ([1st](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/540091), [2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452), [3rd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539453), etc...).
  - While there were some differences in the details, many teams seemed to use a model architecture along the following lines:
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3823496%2Fdba39e3ac9826122837181c473d6b9be%2FMIL.jpg?generation=1729260429260887&alt=media)

    1. Extract feature vectors for each slice using a 2D backbone model.
    2. Pass the feature vectors of each slice through an LSTM/GRU to capture temporal information.
    3. Aggregate the feature vectors of the slices using Attention Pooling or Global Average Pooling (GAP).
    4. Input the aggregated feature vector into the final head to output the classification result.

  - The choice of 2D backbone models varied among teams (with ConvNeXt and EfficientNetv2 being somewhat popular), but they all commonly used smaller models.
  - For feature vector aggregation, many teams used Attention Pooling.
- As for the number of input slices, teams that performed slice index estimation typically used around 3 to 5 slices centered on the estimated index, while teams that did not estimate slice indices used around 10 to 30 slices at equal intervals (padding with dummy slices if necessary).
- Some teams also employed 2.5D models, which treated consecutive slices stacked along the channel dimension like normal images ([2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452#3012803), [11th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539569), etc...).
- Due to space limitations, I won’t go into details about individual architectures, but each team had unique modeling approaches. If you're interested, I recommend checking out the discussions for more in-depth information.

#### Multi-view Input
- Generally, teams followed the annotations, using Sagittal T2 for SCS prediction, Sagittal T1 for NFN prediction, and Axial for SS prediction. However, some teams adopted multi-modal architectures that input images from multiple views.
- There were two main approaches for implementing multi-view input models. One approach was to concatenate the feature vectors just before the final head, while the other was to combine the feature vectors at the 2D backbone stage.
  - The first approach involved processing each view independently using the same steps as in a single-view model (2D backbone -> LSTM/GPU -> aggregate) and concatenating the feature vectors just before the final head to merge them into a single vector ([1st](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/540091), [9th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539690), [10th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539587), etc...).
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3823496%2F7c8f974b7505b96c98c7b36c1683e5f0%2Fmulti_view1.jpg?generation=1729260461167251&alt=media)

  - The second approach involved inputting the feature vectors from all slices of all views into a Transformer Encoder right after the 2D backbone stage, allowing it to learn relationships between the feature vectors. These were then aggregated into a single vector using Attention Pooling or GAP ([3rd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539453), [4th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539443), etc...).
![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F3823496%2F1b0036f5634c2fae35d141e7a378d56a%2Fmulti_view2.jpg?generation=1729260482124477&alt=media)

  - There didn't seem to be a clearly superior method in this competition, but the insights gained from effectively fusing features from different sources could be useful for handling similar tasks in the future.

#### Augmentation
- To make the 2nd stage models more robust against errors introduced by slice index estimation or keypoint estimation in the 1st stage, random shifting of keypoint coordinates or slice indices during training was an effective augmentation strategy ([2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452#3012803), [11th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539569), [12th](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/540001), etc...).
- The [2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452#3012803) place team used 27 cropping patterns during training ([original slice index, ±1 shifted slice index] * [original keypoint, keypoints shifted in one of 8 directions] = 3 * 9 = 27). During inference, they applied a similar technique by generating predictions for these 27 patterns and averaging the results, similar to Test-Time Augmentation (TTA), which greatly improved performance.

#### Noisy Data Removal
- The annotations provided in this competition were noisy (e.g., samples clearly labeled as "normal" were given "severe" labels), and some teams improved their scores by removing such data ([2nd](https://www.kaggle.com/competitions/rsna-2024-lumbar-spine-degenerative-classification/discussion/539452)).
- To detect noisy data, the 2nd team used ensemble out-of-fold (oof) predictions and excluded samples where the difference between the prediction and ground truth label was greater than 0.8, treating them as noise.

- However, when I tried a similar approach in a late submission, the score consistently dropped. I couldn’t replicate the improvement in my environment.
  - The possible reasons could be issues with my reproduction process or insufficient performance of the model used for noise detection. In any case, I realized that this method might backfire under certain conditions, so careful experimentation and validation are necessary when applying it in future competitions.
