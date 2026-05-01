# Solution -- 2nd place

- **Author:** Bohdan Zhurakovskyi
- **Date:** 2016-02-16T15:25:36.087Z
- **Topic ID:** 19003
- **URL:** https://www.kaggle.com/competitions/prudential-life-insurance-assessment/discussion/19003

**GitHub links found:**
- https://github.com/zhurak/kaggle-prudential

---

Hello to everyone! It was an amazing experience! Never thought that a simple Linear Regression could be the best :)

**Main insight: this dataset has no respect to your efforts and overfits whatever you do.  So it is better to concentrate on robustness then accuracy.**

If shortly my final model was the following:

**1. Initial Feature Engineering (taken from public scripts):**

    all_data['Product_Info_2_char'] = all_data.Product_Info_2.str[0]
    all_data['Product_Info_2_num'] = all_data.Product_Info_2.str[1]
    all_data['Product_Info_2'] = pd.factorize(all_data['Product_Info_2'])[0]
    all_data['Product_Info_2_char'] = pd.factorize(all_data['Product_Info_2_char'])[0]
    all_data['Product_Info_2_num'] = pd.factorize(all_data['Product_Info_2_num'])[0]
    all_data['BMI_Age'] = all_data['BMI'] * all_data['Ins_Age']
    med_keyword_columns = all_data.columns[all_data.columns.str.startswith('Medical_Keyword_')]
    all_data['Med_Keywords_Count'] = all_data[med_keyword_columns].sum(axis=1)
    all_data.apply(lambda x: sum(x.isnull()),1)
    all_data['countna'] = all_data.apply(lambda x: sum(x.isnull()),1)

**2. Next step was to calculate prediction for `y=1,2,3,4,5,6,7,8` and `y<3,<4,<5,<6,<7`.** 

To calculate these probabilities I used an ensemble from one `binary:logistic` Xgboost, one `multi:softprob Xgboost`, one `Random Forest` and one `LogisticRegression` (I tried a lot of ensembles but they didn't help).
So overall it added me 13 additional features.

**3. Linear Regression!**

Here was the place when mystery began! I tried a huge amount of regressors and ensembles of them but they never beat the simplest Linear Regression! That puzzle really got me and made me confused for a few days until I realized that all "work" is done during probability calculations. So I decided to concentrate on them hopefully that my model at least won't overfit due to linear model.

**4. The function to search for cutoffs.**
Until last day I used the cutoff function which suggested someone on the forum. It's the one with these code:

    def apply_offset(data, bin_offset, sv, scorer=eval_wrapper):
    data[1, data[0].astype(int)==sv] = data[0, data[0].astype(int)==sv] + bin_offset
    score = scorer(data[1], data[2])
    return score

    offsets = np.ones(num_classes) * 1.3
    offset_train_preds = np.vstack((train_preds, train_preds, X_train['Response'].values))
    for j in range(num_classes):
        train_offset = lambda x: -apply_offset(offset_train_preds, x, j)
        offsets[j] = minim(train_offset, offsets[j], disp = False)

But then I noticed that it is not monotonic so I changed the function to the simple one:

    def digit((x1,x2,x3,x4,x5,x6,x7)):
            res = []
            for y in list(train_preds):
                if y < x1:
                    res.append(1)
                elif y < x2:
                    res.append(2)
                elif y < x3:
                    res.append(3)
                elif y < x4:
                    res.append(4)
                elif y < x5:
                    res.append(5)
                elif y < x6:
                    res.append(6)
                elif y < x7:
                    res.append(7)
                else: res.append(8)
            return res  
 
    def train_offset((x1,x2,x3,x4,x5,x6,x7)):
        res = digit((x1,x2,x3,x4,x5,x6,x7))    
        return -quadratic_weighted_kappa(y_train, res) 

    x0 = (1.5,2.9,3.1,4.5,5.5,6.1,7.1)  
    offsets = fmin_powell(train_offset, x0, disp = False)

In this case the one can get the monotonic cutoffs which is not so overfitted as apply_offset.

Actually thats all. A plenty of work but eventually the simplest the best :)

P.S. Don't hesistate to ask me any question.