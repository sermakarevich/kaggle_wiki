# #7 solution

- **Author:** Evgeny Patekha
- **Date:** 2016-12-22T04:19:18.390Z
- **Topic ID:** 26802
- **URL:** https://www.kaggle.com/competitions/santander-product-recommendation/discussion/26802
---

Congratulations to all winners!

Thanks to Breakfast Pirate for sharing June approach and Panos for information about target structure.

My result based on ensemble of few models. The main idea was to fit target structure (product's proportion at June16, determined by June15+trends and confirmed by Panos - thanks again)  

Main model is weighted sum of probabilities of December+January and June+December+January with weights .3 and  .7. Those months have max correlation with target structure (especially without taxes). I decided to mix these 2 models together at the last day and didn't tune weights properly due lack of submissions' attempts.  

In the main model I inserted probabilities for taxes (reca) from single June15 model, because this months is best for taxes, but not good enough for another products.

Also I built separate model for customers who not new, but have zero products at previous month. This group have small impact of seasonality and taxes and last 6 months have better score (checked on different month of 2016). I inserted result for this group to final result.

And one more model :). I found that e-account had more popularity at 2016. I built model based on last 4 month to determine probabilities of e-account only. I increased probabilities of e-account in the main model if individual model had prob more than .35 (could be tuned better). For other products this trick was not successful.

Mostly I used 5 lag models + max flags for each products for all customer's history, 5 months sums of flags of products, frequencies of combinations of all products at previous months + some of clients features. 

I cleaned data before training - restore some clients missing variables in some month using next non-missing values for each customer. 
Also I significantly reduced spikes at pensions payments. 3 months (March15, May15 and Jan16) had wide drop at nom_pens and nomina. This led to high level of "new" product at next months. My guess it was due of some calendar factors - regular payments was made at next or previous month because holidays or something similar. I filled these months by 1 for customers who had these products constantly before and after for prev 2-5 and next 6 months.

Because of decrease of interest rate for deposits at EU, I killed near 90% of deposits as a new products before training  (for VIP clients less) and all short-term and medium- term deposits at prediction.

Last trick - I switched order at submissions for nom_pens and nomina if they predicted together in another order. 

This competition help me to learn many ways how to fit training model for seasonality. It was very hard and interesting for me.
I hope my information will be useful for somebody else.

   