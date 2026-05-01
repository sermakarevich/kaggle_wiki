# 69th Place - WBF with Threshold

- **Author:** Chris Deotte
- **Date:** 2022-02-15T00:55:13.930Z
- **Topic ID:** 307609
- **URL:** https://www.kaggle.com/competitions/tensorflow-great-barrier-reef/discussion/307609

**GitHub links found:**
- https://github.com/ultralytics/yolov5
- https://github.com/ZFTurbo/Weighted-Boxes-Fusion

---

# Single Model Yolov5L6
Thanks Kaggle for a fun competition. Thank you Kagglers for sharing many great discussions and notebooks! My final solution is a single 10-fold Yolo5L6 without TTA without tracking. Train 3072, infer 3072 img size.

# WBF with Threshold
Just this morning, I realized that the awesome WBF GitHub repository [here][1] doesn't apply a threshold after fusing boxes. So with 10 hours until competition deadline, I updated my final submission and submitted again! It finished just in time and jumped me into Silver!

If you have 10 fold models. And each model is inferred box with `conf = 0.1`. Then afterward when we apply WBF, it is possible that 3 models find a starfish with confidences `0.3, 0.2, 0.1` and the other 7 fold models do not find that box. Then the average confidence is `0.06 = (0.3 + 0.2 + 0.1 + 0 + 0 + 0 + 0 + 0 + 0 + 0)/10`. So we need to remove this box (if we don't wish to have boxes under `conf = 0.1`) as follows:

    WBF_CONF = 0.1
    boxes, scores, labels = weighted_boxes_fusion(ALL_MODELS)
    filtered boxes=[], filtered_scores=[]
    for k, box in enumerate(boxes):
        if scores[k]<WBF_CONF: continue
        filtered_boxes.append(box)
        filtered_scores.append(scores[k])

Using this code boosted my final submission Private LB 0.609 to **Private LB 0.684**! Wow. This is important to do if the competition metric is F2 because we are penalized with too many FP (so it's important to establish a conf threshold). However if the competition metric is `mAP` then it would not matter since with `mAP` we are not penalized for FP (explained [here][8])

# Skip_Box_Thr is not WBF_CONF
Note that `weighted_boxes_fusion` has a parameter called `skip_box_thr`. This filters input boxes not output boxes. In general, this parameter makes no difference because we already use `model.conf = 0.1` which means that we only input boxes with `conf>=0.1` into our WBF. There is no parameter for filtering output boxes. So when competition metric is `F1` or `F2`, we must write our own code like above.

# Model Training - 10 Folds
For my object detection model, I trained 10 folds of `Yolov5L6` with `image size = 3072`, `batch_size = 8`, and `epochs = 10` using 4xV100 32GB GPU. Thanks Nvidia! Training took 2.5 hours per fold (i.e. 15 minutes per epoch). I tried a few image sizes and this achieved the best CV score.

I used @steamedsheep training script [here][2] and @hjulian3833 subsequence CV folds [here][3]. I used the best model each epoch as determined by Yolo F2 metric described [here][4] and [here][5]. I trained using positive frames only.

# Model Inference - 10 Folds
For inference, I inferred 10 fold models with @awsaf49 notebook [here][6]. I inferred at `image size = 3072` with `iou = 0.4` and `conf = 0.05`. I inferred at the same size as training since this achieved the best CV score. I ensembled fold models using @zfturbo awesome WBF GitHub library [here][1] and I added my own WBF threshold shown above at `WBF_CONF = 0.1` (since this was best `conf` for CV score).

# No Tracking, No TTA
Using the public notebook tracking code did not improve my CV score, so I did not use it. In order to infer 10 folds of Yolov5L6 in 7 hours, I did not use TTA.

# CV 0.732, Public LB 0.591, Private LB 0.684
To compute competition metric, I used @bamps53 notebook [here][7]. My final single model achieved 10 fold CV 0.732, Public LB 0.591, and Private LB 0.684

# Thank You
Thank you everyone for sharing helpful discussions and notebooks. My solution was possible because of everyone's generous sharing.

# UPDATE 1 (after comp ended): 
Instead of inferring 10 folds. I just submitted with 5 of the 10 folds and added TTA. The public LB boost 0.018 and the private LB boost 0.011. The private rank boost from 75th place to 40th place! 

# UPDATE 2 (after comp ended): 
Instead of adding TTA, I trained a Yolov5M6 at 3072 with same settings as my Yolov5L6. Then I submit 5 folds out of 10 Yolov5M6 (without TTA) and 5 folds out of 10 Yolo5L6 (without TTA). When using `WBF_CONF`, the result is private LB 0.709 and 20th place! This confirms that `WBF_CONF` is a powerful idea. If I add even more models (with different backbones and use different image sizes), I assume the LB will keep climbing!

[1]: https://github.com/ZFTurbo/Weighted-Boxes-Fusion
[2]: https://www.kaggle.com/steamedsheep/yolov5-high-resolution-training
[3]: https://www.kaggle.com/julian3833/reef-a-cv-strategy-subsequences
[4]: https://www.kaggle.com/sanchitvj
[5]: https://www.kaggle.com/c/tensorflow-great-barrier-reef/discussion/300638#1658343
[6]: https://www.kaggle.com/awsaf49/great-barrier-reef-yolov5-infer
[7]: https://www.kaggle.com/bamps53/competition-metric-implementation
[8]: https://www.kaggle.com/c/vinbigdata-chest-xray-abnormalities-detection/discussion/229637