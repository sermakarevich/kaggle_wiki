# Approach(3rd in public and 8th in private)

- **Author:** xiao9
- **Date:** 2017-11-30T03:41:52.210Z
- **Topic ID:** 44571
- **URL:** https://www.kaggle.com/competitions/porto-seguro-safe-driver-prediction/discussion/44571
---

What a pity that we don't hold on our 3rd place, but it's still an impressive experience. Our best submission bagged 14 models. The key models I think are lr and nn. Here I will introduce the features for my lr model (nn is ironbar's great work). It doesn't have a high score, but helps a lot for bagging since it's really different from other models.
5-fold cv: 0.2856
public score: 0.280
private score: 0.284

1. Original features without calc
2. 2way-interaction features
['ps_ind_04_cat_plus_ps_ind_02_cat',
 'ps_ind_15_plus_ps_car_08_cat',
 'ps_ind_02_cat_plus_ps_car_08_cat',
 'ps_ind_02_cat_plus_ps_ind_03',
 'ps_ind_02_cat_plus_ps_reg_02',
 'ps_ind_08_bin_plus_ps_car_11_cat',
 'ps_car_11_cat_plus_ps_reg_02',
 'ps_car_03_cat_plus_ps_ind_01',
 'ps_car_03_cat_plus_ps_ind_09_bin',
 'ps_ind_01_plus_ps_car_15',
 'ps_ind_01_plus_ps_car_05_cat',
 'ps_ind_01_plus_ps_reg_01',
 'ps_car_04_cat_plus_ps_reg_01',
 'ps_ind_05_cat_plus_ps_car_01_cat',
 'ps_ind_05_cat_plus_ps_ind_06_bin',
 'ps_car_02_cat_plus_ps_reg_02',
 'ps_reg_01_plus_ps_ind_18_bin',
 'ps_car_06_cat_plus_ps_reg_02',
 'ps_ind_06_bin_plus_ps_car_07_cat']
3. 3way-interaction features
['ps_ind_01_plus_ps_ind_02_cat_plus_ps_ind_03',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_ind_04_cat',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_ind_09_bin',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_ind_17_bin',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_reg_02',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_car_01_cat',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_car_05_cat',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_car_09_cat',
 'ps_ind_01_plus_ps_ind_02_cat_plus_ps_car_15',
 'ps_ind_01_plus_ps_ind_03_plus_ps_ind_04_cat',
 'ps_ind_01_plus_ps_ind_03_plus_ps_ind_05_cat',
 'ps_ind_01_plus_ps_ind_03_plus_ps_ind_06_bin',
 'ps_ind_01_plus_ps_ind_03_plus_ps_ind_09_bin',
 'ps_ind_01_plus_ps_ind_03_plus_ps_car_01_cat',
 'ps_ind_01_plus_ps_ind_05_cat_plus_ps_reg_01',
 'ps_ind_01_plus_ps_ind_05_cat_plus_ps_car_03_cat',
 'ps_ind_01_plus_ps_ind_05_cat_plus_ps_car_15',
 'ps_ind_01_plus_ps_ind_06_bin_plus_ps_car_07_cat',
 'ps_ind_01_plus_ps_ind_09_bin_plus_ps_ind_16_bin',
 'ps_ind_01_plus_ps_ind_15_plus_ps_reg_01',
 'ps_ind_01_plus_ps_ind_15_plus_ps_car_02_cat']
3. 4way-interaction features
['ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_08_bin_plus_ps_car_11_cat',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_08_bin_plus_ps_reg_01',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_18_bin_plus_ps_reg_01',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_18_bin_plus_ps_ind_15',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_05_cat_plus_ps_ind_03',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_05_cat_plus_ps_ind_06_bin',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_05_cat_plus_ps_car_01_cat',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_03_plus_ps_reg_01',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_03_plus_ps_ind_02_cat',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_03_plus_ps_ind_04_cat',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_03_plus_ps_car_11',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_car_11_cat_plus_ps_reg_02',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_car_15_plus_ps_ind_01',
 'ps_car_10_cat_plus_ps_ind_10_bin_plus_ps_ind_06_bin_plus_ps_car_07_cat']
4. Do one-hot for all above features

I think there are a lot of potential improvement in 3way and 4way features. 