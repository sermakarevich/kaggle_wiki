# Quick write up of 5th place

- **Author:** chris
- **Date:** 2021-05-18T00:23:02.560Z
- **Topic ID:** 239882
- **URL:** https://www.kaggle.com/competitions/indoor-location-navigation/discussion/239882
---


This was a very fun competition! I actually have a background in this industry (8 years at an indoor location startup) which is what attracted me to participate. I didn't work on the actual location algorithms there however, so this was mostly all new and interesting.

<br />

I planned to write a much longer post with more details and diagrams, but I spent all day today trying to improve my score, so I didn't have time to write it today 😆

<br />

(If you'd like to see more info about any of these steps in a longer post, let me know - I plan to write up more actual details about my models and process)

<br />

Here are the basics of what I did:

<br />

# The Process

<br />

## Step 0. Data exploration

I made a mini web app to explore the data, which was incredibly helpful!  Here's a screenshot of what that looked like:

![Indoor Dashboard](https://i.imgur.com/1sN94Q1.png)

Is it ugly? yes. 😂 but it's also very functional.

<br />

It shows the selected path and all the waypoints for the floor, as well as some sensor data. It also shows the previous end point and next start point of the paths on that floor, as well as the time since the previous end and time until the next path start.

<br />

All of that data was incredibly helpful in understanding how the data was collected, and how different sites and floors varied from each other.

<br />

## Step 1. Predict floors

I used a simple CNN based wifi model, combined with some public RNN notebooks (thank you!) and a bit of the device + timestamp leakage I outlined here: https://www.kaggle.com/c/indoor-location-navigation/discussion/234543 to predict the floor for each path.
<br />
The data leakage probably only affected < 1% of the floor predictions, so it was fairly minor I think.
<br />
I felt pretty good about those floor predictions, so for the remainder of the steps I then kept those predictions constant.

<br />

## Step 2. Predict approximate path x,y centroid using wifi

I tried several RNNs but they either didn't train, or didn't give good results, so I settled on a CNN based model for wifi prediction.
<br />
I predicted both individual waypoint x,y points as well as the entire path centroid (multiple models) and then ensembled that all with a few of the best public notebooks to get approximate x,y positions for the entire path

<br />

## Step 3. Predict relative path "shape" using sensor data

Here's where I think my solution might be a bit unique:

<br />

I split each path into multiple "legs", and then used the sensor data to predict the delta_x and delta_y for each leg individually.  I did this using a CNN for the sensor data + a lot of extra features in a giant model (that I'll detail in a future post), and was able to get a really solid representation of the entire path "shape". (down to about +- 1m MAE per leg).

<br />

I also fine-tuned these models on a per-site basis, which gave it about a 20% boost (according to my training validation split).

<br />

I was worried that the error would compound when I put it all together (especially for longer paths), but that didn't seem to be the case.

<br />

## Step 4. Extensive post-processing to fit that path "shape" into the floorplan at the approximate wifi x,y location

Probably 75% of my time was spent on post-processing, trying to fit the paths (of a predicted shape) onto the floorplan at the predicted wifi x,y point.
<br />
Again, I'll write up more details, but some of the post-processing operations I created were:

<br />

- snap to grid
- progressive snap to grid
- slide to hallway
- break up path and slide to hallway
- slide to waypoints
- break up path and slide to waypoints
- simple iterate and snap forwards
- simple iterate and snap reverse
- center between previous stop and next end points
- revert path based on out of bounds relative distance
- revert path based on out of bounds wifi prediction

<br />

... and more :)

<br />

I would run various combinations of these post-processing steps, automatically reverting the path if it got too far from the predicted path "shape" or predicted wifi x,y point, and then ensembling several runs together to make a submission.

<br />

One big boost was when I realized I should split up the longer test paths into multiple "sub paths", and average those results.

<br />

## Step 5. Final submissions

My final submission were ensembles of those ensembles - either just averaging, or a few extra rules, including only averaging the closest 2 out of 3 predicted points, or checking the path relative waypoint distance or distance from the predicted wifi.

<br />

# What went well

From my background in indoor location, I knew that uncalibrated wifi would only ever get to about 4m - 5m accuracy, which I think played out in the results.

<br />

I knew that I would have to switch to sensor data sooner rather than later, and so the decision to do that quickly gave me more time to explore the sensor data.

<br />


# What I should have done differently

I never really got a good cross validation approach working for the post-processing. 

<br />

I was able to do validation for the CNN models I made, but trying to post process the training data never quite worked out.

<br />

I should have spent more time setting up proper CV for the post-processing of the training data, so I didn't have to rely so much on the public LB for feedback.

<br />


# Overall

I feel like I extracted just about all I could with a dual model + post processing setup... I really tried hard to make a unified single model work, but I kept getting stuck. Good job for any team that made it work!!

<br />

# Thanks!

Thanks to everyone who participated - this was my first Kaggle competition, and a bunch of fun!  I'll post more details in the next few days, and I look forward to competing in the future :)

<br />
