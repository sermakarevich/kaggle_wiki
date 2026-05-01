# [Shared] My detection results of YOLOv3

- **Author:** Guang Chen
- **Date:** 2018-05-21T23:15:45.987Z
- **Topic ID:** 57276
- **URL:** https://www.kaggle.com/competitions/landmark-recognition-challenge/discussion/57276
---

I'm pleased to share my results of object detection using YOLOv3. These results may be useless for your existing model. But if your model cannot rule out some foreground objects (eg. car, bicycle) effectively, I hope it can help more or less. For example, a test image of a motorbike in a close-up view should be a distractor and should be rejected. Some models may not realise it is a distractor because there are also similar images in the training set.

![enter image description here][1]
![enter image description here][2]


These results can be loaded using the latest pickle library. They are stored in dicts. A key is a image_id and a value is the corresponding list of bounding boxes. A bounding box is represented by a tuple in the format below:

(category, score, (x_center, y_center, width, height))

When I ran YOLOv3 the images are resized so that their longer side won't be larger than 1024. If an image doesn't have any side larger than 1024, it was not resized.


md5sum:

test_detection_results.pk bb6a9f3a7b6c22850fc3f68593c315f5

train_detection_results.pk a49f598c67533681a13d6e5b971135f1


  [1]: http://tomorrow.ai/wordpress/wp-content/uploads/2018/05/Figure_1-4.png
  [2]: http://tomorrow.ai/wordpress/wp-content/uploads/2018/05/Figure_1-1.png