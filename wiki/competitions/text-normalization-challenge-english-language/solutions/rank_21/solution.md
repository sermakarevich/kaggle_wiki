# #21 solution

- **Author:** InfiniteWing
- **Date:** 2017-11-21T05:27:13.727Z
- **Topic ID:** 43901
- **URL:** https://www.kaggle.com/competitions/text-normalization-challenge-english-language/discussion/43901
---

My solution is based on [BingQing Wei's public kernel](https://www.kaggle.com/alphasis/bigdata-trick-or-treat-lb-0-9954), then I use several step to optimized it:

### 1. Use xgboost to predict test cases' class:

The model is similar to [XGboost With Context Label Data (ACC: 99.637%)](https://www.kaggle.com/alphasis/xgboost-with-context-label-data-acc-99-637) (the author is also BingQing Wei, big thanks to his work)

In addition, I use extra xgboost model to predict a 4 digit number is 'DATE' or 'CARDINAL'.

### 2. For some class, use customized normalize function to deal with it:

I treat MEASURE, DATE, MONEY, DECIMAL, CARDINAL, and DIGIT. Because they have specific form. Each customized normalize function can reach from 98.9% to 99.7% acc. (But my customized normalize function can't handle some rare case, such like Sept. 21th 2017. I'm wondering that did the top team have smarter way.)

For example, to deal with the 'DECIMAL' class. I will use a function to normalized it.

        def decimal2word(key):
        #
        # 100% acc if change
        #
        if(len(key.split()) == 2):
            # e.g. 0.21 million
            unit_words = ['hundred', 'thousand', 'million', 'billion']
            if(not is_decimal(key.split()[0])):
                return key
            else:
                if(((key.split()[1]).lower() in unit_words):
                    return decimal2word(key.split()[0]) + ' ' + (key.split()[1]).lower()
                else:
                    return key
        else:
            if(not is_decimal(key)):
                return key
            digit_dict = {'0': 'o', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine'}
            out = []
            if(key[0] == '.'):
                # e.g. .021 to point o two one
                out.append('point')
                for v in key.replace('.',''):
                    out.append(digit_dict[v])
            else:
                n1, n2 = str(int(key.split('.')[0])), key.split('.')[1]
                
                out.append(digit2word(n1))
                out.append('point')
                if(len(n2) == 1 and n2[0] == '0'):
                    out.append('zero')
                else:            
                    for v in n2:
                        out.append(digit_dict[v])
            word = ' '.join(out)
            return word

### 3. Use xgboost to deal with binary ambiguous case:

Binary ambiguous case such like the '-' and the ':', which have two target norm, original char and 'to'. With xgboost model, it's able to handel ~98% precision and ~99.3% recall.



## Thanks for reading

P.S. I feel like this picture after finish this competition. Waiting for more intelligent solution!
![act as ai][1]


  [1]: http://cdn3.collective-evolution.com/assets/uploads/2014/10/Human-Computer.jpg