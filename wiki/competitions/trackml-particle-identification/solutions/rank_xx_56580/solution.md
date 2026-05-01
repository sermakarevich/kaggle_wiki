# solution for LB score 0.24

- **Author:** hengck23
- **Date:** 2018-05-11T18:18:44.240Z
- **Topic ID:** 56580
- **URL:** https://www.kaggle.com/competitions/trackml-particle-identification/discussion/56580
---

there are mainly 2 kind of tracks:

- blue: those exit at the cap detectors

- red: those exit at the cylindrical detectors

 they require different parameters to detect them. You can tune the parameters of of the reference code of dbscan and hough transform (from https://www.kaggle.com/c/trackml-particle-identification/discussion/55708) to  detect them separately.

As an example, here are my results.

  ![enter image description here][1]

Note: spend some time to draw out the results. you can discover how to tune the parameters of your algorithm by observing the results.


  [1]: https://storage.googleapis.com/kaggle-forum-message-attachments/327514/9404/combine1.png