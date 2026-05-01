# [11th place solution] YOLOv5 + VFNet + EfficientD6

- **Author:** nvnn
- **Date:** 2021-03-31T00:34:52.103Z
- **Topic ID:** 229615
- **URL:** https://www.kaggle.com/competitions/vinbigdata-chest-xray-abnormalities-detection/discussion/229615

**GitHub links found:**
- https://github.com/ZFTurbo/Weighted-Boxes-Fusion
- https://github.com/ultralytics/yolov5

---

Congratulation to all and thanks to Vingroup Big Data Institute for this interesting competition.
So here are some essential points of my solutions.

**1. Summary**
- 2 classes classifier: efficientnetB6
- object detection: Yolov5 (yolov5x, yolov5l, yolov5x + ASFF head, yolov5-p6) + EfficientD6 + VFNet
- Preprocessing boxes: WBF(IOU=0.7)
- Post-processing: customized WBF (this customization brings 0.015mAP improvement)
- Train yolov5 with quadruple mean teachers.
- Ensemble

**2. Classification models**
- For 2 class classifier, I slightly modify [this notebook](https://www.kaggle.com/solosquad1999/vinbigdata-train-efficientnet-2-classes). Thanks to @solosquad1999 
- I use efficientnetB6, image size 768.
- My 2 class classifier achieves a AUC of 0.992 and AP 0.96.

**3. Detection model**
- Yolov5: 
    - I use 3 models from [yolov5 repo](https://github.com/ultralytics/yolov5) (yolov5x, yolov5l and yolov5-p6) and yolov5_asff from this [pull request](https://github.com/ultralytics/yolov5)
   - I add mosaic2 and mosaic3 and use it together with mosaic4 from yolov5 repo.
   - I train each model 60 epochs at image size 640. I didn't test larger image size. 
   - A single model has CV around 0.42 and LB score ~0.2-0.25
- VFNet: 
   - I use VFNet (resnet101) model from mmdetection and add more augmentation (Noise, RandomBrightnessContrast, etc). 
   - My VFNet model works as good as yolov5, CV ~0.42 and LB 0.24.
- EfficientD6: I train EfficientD6 at image size 512x512, it gives me better CV (0.43) but lower LB (0.2). I can't use larger image size because of limited GPU VRAM.

**4. Training with mean teachers**
![](https://i.ibb.co/jT2RH7S/Untitled-Diagram.png)

`loss = yolov5_loss + alpha*consistency_losses`
`alpha` is calculated using this function
```
def sigmoid_rampup(current_epoch, rampup_epoch=5):
    """Exponential rampup from https://arxiv.org/abs/1610.02242"""
    if rampup_length == 0:
        return 0.1
    else:
        current = np.clip(current, 0.0, rampup_length)
        phase = 1.0 - current / rampup_length
        return 0.1*float(np.exp(-5.0 * phase * phase))
```
Using mean teachers improve CV ~0.02mAP, However, it does not add much diversity when ensemble.