# 18th Place Solution

- **Author:** Theo Viel
- **Date:** 2022-10-28T09:11:30.620Z
- **Topic ID:** 362640
- **URL:** https://www.kaggle.com/competitions/rsna-2022-cervical-spine-fracture-detection/discussion/362640
---

#### Intro

This was a really interesting competition, thanks to the hosts for organizing another cool medical challenge.
Thanks also to my teammates @optimo and @tivfrvqhs5 for the awesome competition. David and I joined @optimo's team shortly before the team-merge deadline when he was already at LB 0.4, which gave gave us a week to improve his already great pipeline.

I will keep the write-up short but feel free to ask any question in the comments.

#### Solution

<a href="https://ibb.co/DDpJSM1"><img src="https://i.ibb.co/RpyFV6g/rsna.png" alt="rsna" border="0"></a>

Our overall solution is a 3 stage pipeline with additional stuff on the side, illustrated above.
1. Predict fractures the same way as the public kernel. We use a custom 3D-CNN model for sampling frames in the right vertebra, as well as available fractures bounding boxes.
2. Re-use the same pipeline in 2.5D feeding 5 frames and adding a LSTM head
3. Switch to study level feeding predicted probabilities for all the slices to a small RNN or 1D-CNN. We also add the probability of the highest confident fracture box of a yolo-v5-l. 


#### Comments

- The 2nd model was quite tricky to make work, and we did not have the time to use a better cropping than the 384 center crop, but we had the csv with vertebrae centered crops ready. Joining late is tough.
- 3D models did not really work for us, but probably because they required a lot of tricks to function optimally.
- Our models don't even look great at detecting fractures, but the study-level model does a good job exploiting the signal
- I was optimizing the wrong metric (because of normalization) until the last day, switching to the correct implementation helped quite a lot 

Thanks for reading, hope to see you all on the next medical imaging comp =)