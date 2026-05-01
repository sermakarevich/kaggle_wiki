# Summary of our method

- **Author:** Tencia
- **Date:** 2016-03-15T06:37:04.330Z
- **Topic ID:** 19524
- **URL:** https://www.kaggle.com/competitions/second-annual-data-science-bowl/discussion/19524
---

Hello everyone,

We wanted to share a quick summary of our method. We had a great time on this competition and learned a lot by working with this data, which is interesting by itself and we’re very glad it is also potentially useful as a real life medical problem. We will briefly explain our approach here and post full documentation in a couple of days.

Our method uses an average of 10 different fully convolutional neural networks (different architecture, input image size, or pre-processing transformation on the image), which output segmentation results for individual MRI images. We trained on the Sunnybrook data set which has one MRI image as input and the contour of the LV as output. We manually added to the training image set some additional images (in total ~200 images). Adding these improves the performance of the network significantly, and we believe the result can still be significantly improved if more training images are added. We found ensembling only improves the result slightly (something like 0.0096 for the best single network to 0.0093 in train set).

For the preprocessing, we tried a combination of different things:

	1.	Use the time variance of the images to determine a preliminary center of the LV and bounding box and crop from the center. 

	2.	We rotated the images so all the cases are aligned to the same direction.

	3.	For the input image augmentation, we did random rotation, shift, and contrast normalization.

Models were trained on two GPUs, NVIDIA GTX 970 and 980Ti. The entire model takes about 4 days to train and evaluate if both GPUs are used. We used Python, Theano, Lasagne, and cuDNN for neural network implementation.

The CNNs can detect the contour amazingly well for high-quality images. Once we have the contours, the volume is calculated basically as V_preliminary = \sum (area_i*thickness) and maximum and minimum volume can be determined. We hypothesized that much of the error comes from the end slices, where a human can decide to include it or not. With this in mind, we did a final fitting to correct some error, with a function V_pred = V - \beta * sqrt(V) and it does much better than a simple linear fitting.

To deal with some extreme cases that our CNN model cannot predict good volumes for, we developed 

	1.	a sex-age model ( score ~ 0.036 ) (basically the same as https://www.kaggle.com/c/second-annual-data-science-bowl/forums/t/18375/0-036023-score-without-looking-at-the-images)

	2.	 a model based only on a single SAX slice. Score ~ 0.015

	3.	A model based on the 4-chamber view. We hand labeled many of these images to train this model. Score ~ 0.017

	4.	We took the average of these three models (which scores ~ 0.013) as the default model, if our SAX-based CNN model fails, we took the result from this model. 

We also tried a Fourier-based segmentation method which gives a score about 0.016. Since it is quite complicated and does significantly worse than the CNN, after the early stages of the competition we dropped this model entirely, to simplify our work and code.

Some observations:

1. A lot of our effort was spent cleaning up data and dealing with edge cases. As kunsthart found, much of the error came from just a few cases, and in one case fixing a single prediction in the validation set dropped our score from ~ 0.0102 to 0.0098.

2. The CNN architectures we used were relatively small. We found that adding capacity did not improve results, though we did not experiment much with different types of architectures or activation functions.

3. Batch normalization helped enormously, as did using a modification of the Sorenson-Dice Index as the segmentation objective function, rather than binary cross-entropy.

4. We did no test-time augmentation due to time constraints, this might have helped.

We’ll write up a full documentation of our model in a couple of days. Thanks to Kaggle, Booz Allen Hamilton, and the administrators for running such an interesting and engaging competition, and to our fellow competitors :)