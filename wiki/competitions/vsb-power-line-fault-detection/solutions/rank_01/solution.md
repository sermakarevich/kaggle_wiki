# Overview of 1st place solution

- **Author:** mark4h
- **Date:** 2019-03-28T11:19:11.677Z
- **Topic ID:** 87038
- **URL:** https://www.kaggle.com/competitions/vsb-power-line-fault-detection/discussion/87038
---

Congratulation to all the winners and thanks to VSB for hosting the competition.

I'll provide an overview of the approach I took here. If you want to take a closer look I have uploaded the [winning kernel](https://www.kaggle.com/mark4h/vsb-1st-place-solution).

Like everyone has been discussing, it was challenging to cope with the peculiarities of the dataset. I didn't use any specific CV technique to prevent over-fitting, instead I spent most of the time trying to understand the data. In the end my best model was a simple LightGBM model, with some preprocessing of the data and a small number (9 in total) of features based on the patterns common to the train and test data. 

Preprocessing:

    • I spent some time trying to denoise the traces but in the end came to the conclusion that it was just as likely to remove signal as it was noise
    • Instead I focused on finding a way to pick a threshold for each trace to separate the peaks (signal) from the noise
    • First I found the local maxima in the data with a window size of 51. I picked the window sized based on the data.
    • I then used a knee point detection to find the noise floor. I ordered the peaks from highest to lowest and then looked for the point where the height of the peaks flattened off.

Features:

For each peak identified in the preprocessing I then calculated a few features, of which the first 2 where the most important:

    1. The absolute height of the peak
    2. The RMSE between the peak and a sawtooth shaped template. I picked this because I noticed this sort of shape was common in traces marked as faulty
    3. The absolute ratio of the peak to the next data point
    4. The absolute ratio of the peak to the previous data point
    5. The distance to the maximum, of opposite polarity to the peak, within a window of 5 either side of the peak

For the features I fed into the LightGBM model I then aggregated the peak features for each measurement ID. The model was trained on the measurement ID instead of the signal ID because there were a number of examples in the training data where it looked as if all 3 signal traces had been marked as faulty even though only one had any obvious signs of a fault. Some of the features were calculated for only certain portions of the phase of each signal so I phase resolved the position of each of the peaks. The features I then calculated, of which the first 5 were the most important, for each measurement ID were:

    1. The total number of peaks
    2. The number of peaks in quarters 0 and 2
    3. The number of peaks in quarters 1 and 3
    4. The mean “sawtooth” RMSE value in quarters 0 and 2
    5. The std height in quarters 0 and 2
    6. The mean height in quarters 0 and 2
    7. The mean value of the ratio with the previous data point feature in quarters 0 and 2
    8. The mean value of the ratio with the next data point feature in quarters 0 and 2
    9. The mean value of the absolute distance to the opposite polarity maximum

Finally, I trained a LightGBM model using 5 fold CV but repeated 25 times using a different seed for the CV split each time.

It would be great to get peoples thoughts on this approach.

mark4h