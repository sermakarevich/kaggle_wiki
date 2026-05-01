# 21st place submission

- **Author:** Mark Worrall
- **Date:** 2017-06-30T15:22:30.827Z
- **Topic ID:** 35570
- **URL:** https://www.kaggle.com/competitions/sberbank-russian-housing-market/discussion/35570
---

Okay, not a winning script (very keen to see the top scripts) but hope some find useful!

Firstly, thank you all for a fun and challenging first competition. Despite the final position I do think luck played a large part here though I was true to my desire to try not to overfit the leaderboard at any point (aside from the magic number script I submitted last week my highest position was about 1,300th , with a score of ~0.315). As this was my first competition it was a real challenge to juggle the many issues the dataset threw up, particularly as I was building out a code base from scratch for all the models, CV and stacking (in R). Here is what I did:

•	**Data cleaning/imputation:** went back to the drawing board on this many times. Did a variety of things from flagging outliers to cleaning obvious errors manually and some time imputing all missing data from key features (mainly internal) using missForest. Certain key features were encoded in different ways and new ones created based on the location data @Chippy kindly provided. Spent some time trying to model the dodgy house prices (i.e. tax dodge prices that were on average 70% lower than their fair values) using classification models to then feed the probability in as a meta-feature.

•	**Base models:** a mix of ‘linear’ models (glmnet, mars, svm), ranger (fast random forest implementation), xgboost on all features (with and without NAs) as well as weaker models which were feature restricted (i.e. location model, internal, area, partial least squares on all café data, pca on all sub area data, kNN). In hindsight for the stacking the models were not diverse enough though did fit on a range of target variables: price, log price, log price per sqm, cpi adjusted etc…  Used per full_sq models as it became clear early on the most dominant feature was floor space. Tried clustering with limited success.

•	**CV:** probably the hardest part. Ultimately defined 6 CV ‘regimes’ for the data which varied from stratifying it based on sub_area and productType to down sample dodgy properties (thanks @raddar) to removing all data before 2013 and anything dodgy in the target variable. 

•	**Stacking:** Fit all base models across all regimes and stacked across all regimes using a variety of methods, probably the weakest area due to inexperience. Linear stacking (mars, glmnet, lm) seemed to perform the best though was unsure how it would generalise. Tree stacking seemed to overfit and fwls wasn’t successful. Did spend a fair amount of time stacking as it became clear lots of the models were very unstable, despite being correlated (i.e. the price prediction for a single property varied quite a lot per regime).

•	**Final submission:** in the end just blended the stacking models that were robust across all regimes, with a slight bias down due to the inability to capture the time component reliably. I also submitted a non-biased down entry to try to be true to my local CV performance. Idea was to be as robust to the noisy data as possible.

•	Note on time component and macro data: had no luck modelling this reliably and given the noisy nature of financial data wasn’t convinced I could capture it reliably enough to trust. Only real final use of macro data was lagging cpi and rent prices of 2 bed apartments (and taking geometric average of these as a feature) which seemed to capture the time component of some major regions (once adjusting for floor space) but wasn't stable on public leaderboard . As painful as it was to just bias all submissions down slightly I hoped this would be more robust than keep probing the leaderboard. 

Undoubtedly lucky with my final submission as I submitted my second best model though had ~10 that would have scored in top 100. In summary, I learnt an awful lot with even more learning points to consolidate before the next competition!

Comments welcome!

Cheers,

Mark
