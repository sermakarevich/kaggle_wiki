# Solution to Duplicate Problem by Reverse Engineering (0.0005 Boost)

- **Author:** Ahmet Erdem
- **Date:** 2018-05-08T06:26:03.710Z
- **Topic ID:** 56268
- **URL:** https://www.kaggle.com/competitions/talkingdata-adtracking-fraud-detection/discussion/56268
---

As you have all noticed, there were duplicate samples with different labels. I will chronologically explain how I found a solution for it. 

In the middle of competition, I think I have found time_to_next_click on [ip, app, device, os] feature earlier than public kernels and most of the LB. There was a discussion about the fact that click ids are not sorted. @Bojan stated that click ids are leaky in some TalkingData competitions. At that time, I didn't take this comment serious, and I even made a joke about IP%27. Maybe, some people had believed due to my high score which is actually thanks to relatively early discovery of time_to_next_click feature but not leak.

Then I have put serious thinking effort on two things: Why time_to_next_click works best in [ip, app, device, os] group but nothing else like channel? Why there are duplicates with different labels?

My theory is TalkingData has 2 tables: Clicks table C(click_id, ip, app, device, os, channel, time) and Downloads table D(ip, app, device, os, time). So, the labels we see are not necessarily real downloads. This is how TalkingData maps D to C. If you check download times, some of the apps are downloaded 12 hours after they are clicked. This is not realistic. So a download in D is mapped to **the latest** click on C which has the same **(ip, app, device, os)** . **channel** is not important because there is no such thing as channel of a download. Then I noticed that we don't know which click is the latest if they are in the same second. I thought I can try ordering them by click_id, but this information is not available in training set. Then I thought if my logic is correct I can order the training set by (time, is_attributed) if and only if I have one time delta feature which is on (ip, app, device, os).

So, sorting the training data by **(time, is_attributed)**, and the test data by **(time, click_id)** gives +0.0005 boost on public LB if the time delta feature is used. It doesn't work with other time deltas because sorting by (time, is_attributed) is not valid for them and leak wrong information.

Maybe others have better solution for this, but for me it was a big discovery. Since it was not a random discovery but serious thinking effort, I couldn't feel comfortable to share this during the competition.