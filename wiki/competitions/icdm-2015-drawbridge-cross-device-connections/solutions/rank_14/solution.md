# Solution from Team Monkeys

- **Author:** senbong
- **Date:** 2015-08-25T20:05:32.517Z
- **Topic ID:** 16126
- **URL:** https://www.kaggle.com/competitions/icdm-2015-drawbridge-cross-device-connections/discussion/16126
---

Thanks for the competition host and all competitors to make this competition interesting and fun. Our team places 14 in the leaderboard (the most heart breaking thing is we can improve our prediction significantly after removal of all cookie with unknown handle, 0.863723.... ==). Below are our approaches:

1. To reduce the dataset, we find the device and cookie id pair which share at least one IP. The IP must be non-cellular IP or cellular IP which appears less than 10 different cookie ids (using this filtering method, we can reduce the dataset approximately 7M samples and it covers around 97.5% of all the positive samples.
2.  Instead of forming device-cookie pair, we construct dataset using device-handle mapping. For handle with more than one cookie, we aggregate the data by taking average value for integer value feature. For categorical data, we take the mode (known value has higher priority than unknown value).
3. For categorical feature, we estimate the lower bound of conditional probability to capture the information of likelihood between different device type/os to computer os/browser version, device country to cookie country.
4. Most of our features are generated from IP-related data. We have found that the sum of IP frequency in id_all_ip.csv is higher than the frequency in ipagg_all for some IP. Our guess is that there might be some hash collision for the IP value therefore we remove those IPs for some of our IP-related features. We have calculated the total id shared by the overlap IPs, total device/cookie id shared by the overlap IPs, number of non-cellular IPs, device ids to cookies id ratio, etc. Another important feature is to calculate the (sum of IP frequency)/(IP freqency in ipagg_all.csv). 
5. For the property features, we multiply property frequency with the corresponding property category vector, and then calculate the vector sum for the corresponding cookie_id and device_id. After that, we divide the sum of min over sum of max. We have found that this feature is quite important and it is the only property related feature for our model.
6. There are 171 features and we use xgboost as our model. We thought there might be useful to use cookie-cookie model & device-device model to improve our performance. However, there is not much success.

We are looking forward to seeing other competitors to share their approaches.
