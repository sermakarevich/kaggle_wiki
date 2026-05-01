# Pure ML solution 0.768 Public/ 0.692 Private

- **Author:** Vicens Gaitan
- **Date:** 2016-06-28T16:22:33.847Z
- **Topic ID:** 21931
- **URL:** https://www.kaggle.com/competitions/draper-satellite-image-chronology/discussion/21931

**GitHub links found:**
- https://github.com/gaitanv/Draper

---

Pure ML (blind) analysis  getting 0.76786 in  Public and  0.69209  the Private Leaderboard. I’m convinced that with more training data, this methodology can get a score of  .8x or even .9x 

**FEATURE GENERATION** (most of the tools are available at https://www.kaggle.com/vicensgaitan/draper-satellite-image-chronology/image-registration-the-r-way )

**a)	Key point detection**
For each image: 
 Detect keypoints points using Harris.  
Generate descriptors:  30x30 (downsampled to 9x9) oriented patches for each keypoint 

**b)	Inter set registering**: For all sets, for every couple of image: Identify common points using RAMSAC and fit a homomorphic transformation.  Keep values of the transformation and patches for the identified inliers

**c)	Extra set registering:**  sampling from the full database of descriptors, using knn, find candidates to neighbor sets, and then register every possible image from one set to every image to the second set.  Look for “almost perfect” matching taking into account a combination of  number of identified common keypoints and the rmse in the overlapping region as a mathing value

**d)	Set Clustering:**  using the previous matching information built a graph with sets as nodes and edges between neighbor sets  with weight proportional to the matching value.
The connected component of this graph gives the set clusters without need to explicitly georeference the images.

![enter image description here][1]

**PATCH LEVEL MODEL  (Siamese gradient boosting)**
The model is trained over pairs of common keypoints in images of the same set, trying to predict the number of days between one image and the other (with sign).The features used are:

*Patch im1 (9x9), Patch im2 (9x9), coefficients from the homomorphic transformation (h1..h9) , number of inliers between both images and rmse in the overlapping region*

The model is trained with XGBoost to a reg:linear objective using 4-fold cross validation  (assuring that images in the same cluster belongs to the same fold)
Surprisingly, this model is able to discriminate the time arrow quite well

![enter image description here][2]


**IMAGE LEVEL MODEL**

Average the contribution of all patches in an image. Patches with absolute value of prediction below certain threshold level *alpha* are discarded. If the Patch Level Model were “perfect” this will result in the average of difference in days from one image to the rest of images in the set, so the expected values for an ordered set will be -2.5,-1.5,0,1.5,2.5 respectively.  In practice, the ordering is calculated by sorting this average contribution.

Additionally, the average is refined by adding the average of images from overlapping sets (using the graph previously defined) weighted with the edge value times a coefficient *beta*, and iterating until convergence.  

The local CV obtained is around 0.83 +/-0.05

The optimal *alpha* and *beta* are adjusted using public leader board feedback ( training set is not enough representative of test set)  and as expected, there were some overfitting and a dropping of five positions in the private leaderboard… :(


  [1]: https://github.com/gaitanv/Draper/blob/master/Clusters.png?raw=true
  [2]: https://github.com/gaitanv/Draper/blob/master/holdout.png?raw=true