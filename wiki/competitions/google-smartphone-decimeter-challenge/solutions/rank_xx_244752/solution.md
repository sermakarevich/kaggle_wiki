# Our Current Approach and What We're Interested to

- **Author:** colum2131
- **Date:** 2021-06-08T07:03:15.990Z
- **Topic ID:** 244752
- **URL:** https://www.kaggle.com/competitions/google-smartphone-decimeter-challenge/discussion/244752
---

Our team recorded public LB4.536 with only post processing based on baseline locations. However, we feel that there is a limit to post processing alone, and are interested in what approaches other participants are using. 

So, this is a discussion I would like to hear how everyone is approaching this competition.
If you can answer any of the questions below, feel free to do so!

**Question:**

1. Do you use machine learning?

2. Do you use IMU data?

3. Are the absolute positions you are using them of the baseline?

4. In the [Indoor Location & Navigation competition](https://www.kaggle.com/c/indoor-location-navigation), a method called cost minimization was used to improve the accuracy of absolute positions using relative positions (see [this page](https://www.kaggle.com/saitodevel01/indoor-post-processing-by-cost-minimization) for more details). Therefore, do you use cost minimization?

5. Do you use RTKLIB([details](http://www.rtklib.com/))?

**Here is our team's response:**
1. Do you use machine learning?
-> We use it indirectly as part of the post-processing, but not directly to estimate the positions.

2. Do you use IMU data?
-> No, we don't use it now. We're working on the location estimation model.

3.  Are the absolute positions you are using them of the baseline?
-> Yes. We are working on a model to estimate the positions from GNSS derived data, but currently baseline positions are more accurate.

4. Do you use cost minimization?
-> No. This is because we have not been able to estimate the relative positions.

5. Do you use RTKLIB?
-> No, but we are trying to use RTKLIB for RTK positioning

If you have any other questions, please leave them in the comment :)


#### Reference
* [indoor - Post-processing by Cost Minimization](https://www.kaggle.com/saitodevel01/indoor-post-processing-by-cost-minimizationA) created by [Akio Saito](https://www.kaggle.com/saitodevel01)
