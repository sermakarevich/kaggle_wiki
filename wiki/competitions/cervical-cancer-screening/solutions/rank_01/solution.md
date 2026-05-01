# Winning Solution and insights

- **Author:** Giulio
- **Date:** 2016-02-02T00:08:27.400Z
- **Topic ID:** 18691
- **URL:** https://www.kaggle.com/competitions/cervical-cancer-screening/discussion/18691
---

Thanks Kaggle and Genentech for the fun competition and the challenging data.

Despite some problems with the data (see below) this has been a really exciting competition for me. Unlike the typical Kaggle competition, this was fundamentally a feature engineering competition and I was really eager to see where I stood among top Kagglers in one of the  most important portions of the ML pipeline. 

Dear Kaggle, wouldn't be nice to think about a new subset of Kaggle competition that are not only focused on feature engineering, but go to the extent of allowing submissions with only one model (maybe a given choice, like XGB - could even be embedded in the scoring process). Anyways, wild hopes aside here's a little bit about my team's approach.

Michael and I dividend and conquered throughout the competition. I focused on feature engineering, Michael did all the modelling. This worked perfectly because I wanted to do as little modelling (and especially ensembling) as possible (I just came to hate that part of Kaggle and that's why I retired from competitive machine learning last summer) and Michael had some of the best modelling skills I have seen on Kaggle.

I'll let Michael describe his approach, essentially a blend of custom coded neural networks and XGB. I used throughout the competition the same simple XGB to measure performance improvement.

From a feature engineering perspective my mindset was very simple:

**FIND THE LEAKS**

The single most important piece of data was actually not in the dataset. Was what Wendy said very early in the competition:

*"We filtered out some records that are too relevant, records that is direct evidence that the person is a cervical cancer screener or not."*

Now, I do not argue the skills of those preparing the dataset, but it's really hard to remove records from a relational database without leaving bread crumbs behind you.
So, I set myself to look for those crumbs while I was modelling other things I knew had predictive power.

The two major sources of leakage I found were:

-**absence of a claim line**: claims are submitted with several lines, each reporting a specific procedure. If you remove a record the claim will show an incomplete sequence of lines (i.e. 1,2,3,5,6). In general this alone did not have predictive power, probably because of how the 0 portion of the dataset was sampled, maybe Genentech intentionally removed random records from the 0 population, maybe they removed sensitive records (like HIV). I can only guess. But the absence of claim lines in conjunction with the presence on the same claim of certain diagnoses and/or procedures turned out to be a strong predictor.

-**absence of a claim_id in the procedure table when the same claim_id was present in the diagnosis table, and vice versa**. Each claim has got to have procedures and diagnoses. That's just how claims are billed and there is no way out of that. So the absence of one portion was a strong indicator of a record being removed. It actually turned out that the presence of a handful of diagnosis (obgyn visit type of diagnosis) was .999 correlated with the target when no procedure code existed for the same claim, and that accounted for over one third of the population. Michael and I figured out this last Friday and that alone sky-rocketed our (at that time) single best model from .952 to .9628 (which I think also explained Medrr jump from .94 to .95 a few weeks back). This feature alone I estimate can give you a .84 ROC.

Other than those two, I modelled all the relationships that made sense from a industry perspective:

1) diagnosis strongly associated to the target

2) procedures strongly associated to the target

3) physicians strongly associated to the target (the idea being, if you go to a provider that always administers the screening you are more likely to get the screening)

4) surgeries and drugs brought relatively low predictive power. This was interesting. I expected surgery not to bring much power because pap smears are quick test performend in the provider office. But I had expected drugs to bring a lot of predictive power because US guideline suggest that no oral contraceptive prescription should be written without a pap smear being performed first.

5) combinations of diagnoses and procedures on the same claim, which has more predictive power that the same two diagnosis and procedure found on different claims. This type of same-claim-interaction would not be captured if you only modelled OHEncoding of diagnoses and procedures independently.

6) procedure and diagnosis by claim type and place of service (the intuition being that it is more likely for the same diagnosis/procedure to be associated to a screening when the place of service is a provider office than (say) a hospital).

7) procedures and diagnosis by provider specialty (the intuition being that certain diagnosis are more likely to be correlated to a screening if they are performed by (say) an OBGYN than by (say) a Family Physician or a Cardiologist).

I used both OHE features  (which in general I limited to >50 support and >.7 avg(is_screneer)) as well as features based on the target distribution (i.e. count of times a member had a procedure or diagnosis with avg(is_screener)>.9).
My final best single model had 400 dense features (and I bet there would have been no loss of predictive power with 200 or less) and a total of <100k features.
It scored .9648 in validation and .9628 on the lb.

Aside from the leaks, the key part of my work was error analysis. I knew that I could have done a decent job a guessing screeners if I reviewed their entire claims history. So I used cross validation to generate predictions on the train set, reviewed a couple of those patients with the largest errors and tried to figure out what I was missing. I ended up focusing on false negatives. For me it was far easier to spot patterns in people that were supposed to be classified as screeners and weren't than finding ways to correctly classify patients who showed an overwhelming propension to be screeners but actually weren't (those might have been people "scared of taking the test", "opposed to the test on principle",...the type of things you cannot really model with the data at hand).

The competition was a roller-coaster ride. There was no day when I didn't think "we have a top 4 in the bag" and, a few hours later, "there is no way we'll ever do a top 4".
The last 10 days progress has also been outstanding. I remember chatting with Michael about this a couple of weeks from the end, and at that time we both agreed that "a high .94, low .95" was going to be enough to take a top-4. Boy, were we wrong!

Wanted to congratulate Dmitry, Kohei, Gilberto and Lucas, n_m, and sad faces team, you guys were all amazing. Huge congratulations to all on a hard fought competition!

And please Lucas, keep kicking that f*** cancer in the nuts!
