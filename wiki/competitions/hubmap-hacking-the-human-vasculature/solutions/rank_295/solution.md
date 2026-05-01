# public 9th / private 295th achieved private 0.575 with single modification

- **Author:** YYama
- **Date:** 2023-08-01T08:34:16.650Z
- **Topic ID:** 428392
- **URL:** https://www.kaggle.com/competitions/hubmap-hacking-the-human-vasculature/discussion/428392
---

Despite achieving 9th place in the public leaderboard, I experienced a frightening shakeup, ending up at 295th place in the private leaderboard. However, many of the techniques I used proved effective in the private leaderboard, enabling me to achieve a score of 0.575 (equivalent to 4th place) by making just one modification to the 295th place code. Below, I will share the methods used and my reflections.

### Method Overview:
I primarily utilized "mmdet" and employed ensemble learning with numerous models. I had hoped to use YOLO v8 and v7 as well, but the host did not disclose their availability, so I had to abandon the idea.

For the ensemble, I made modifications to the "WBF" (Weighted Box Fusion) to use it with masks. Additionally, the major innovation was not limited to instance segmentation models but also involved using object detection models. I performed WBF based on bounding boxes and made mask predictions solely using the instance segmentation models. I used the object detection models only to calculate confidence scores. As you can see from the predictions, the models made far more predictions than needed. Given the nature of the evaluation metric, mAP, it was evident that properly aligning confidence scores could significantly improve the overall score.

### Models
The following is a list of the models used:

Instance Segmentation Models:
* Mask2Former
* MaskRCNN + various ConvNext v1 and v2
* Cascade RCNN + various ConvNext v1 and v2
* MaskRCNN + Swin Transformer
Other: MaskDino doesn’t work well.

Object Detection Models:
* DINO
* Mask2Former (used only for object detection part)
* Diffusion Det
* ViT Det
Other: yolox doesn’t work well

### Major Flaw:
I combined the outputs of the mask models using addition during post-processing. This resulted in improvements in ds1 (average IoU) and the public cross-validation (CV) score. However, as many of you may have noticed, when applying post-processing, the score on the private dataset degrades significantly. This indicates that the ds1 and private datasets have entirely different annotation tendencies. The annotations provided for ds1 were quite rough, and the dilation technique seemed effective due to this. One of the hosts mentioned that annotations were done in the same manner for both public and private datasets, but this information turned out to be inaccurate.

### Single modification to achieve private 0.575:
Anticipating that the annotations for the private dataset might be more substantial, I submitted two versions: one with post-processing and another without. However, as mentioned earlier, during the ensemble mask generation, I was merely adding the masks instead of using averaging or voting. This method worked well for ds1 and the public dataset. On the other hand, I should have easily foreseen that if the private dataset had accurate and precise annotations, this approach could significantly reduce the score (which I overlooked).
Therefore, instead of adding the masks, I changed to using voting. This simple change dramatically improved the score from 0.397 to 0.575.

<div style="text-align: center;">
  <img src="https://pbs.twimg.com/media/F2avc0eaEAEmdvL.jpg" style="max-width: 450px; display: block; margin: 0 auto;" alt="score">
</div>

### Reflections:
One of the points I regret is being content with just having two submissions: one with post-processing and one without. Since I could have diversified the risks, I should have prepared submissions that could adapt to both small and accurate annotation masks.