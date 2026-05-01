# Location of left ventricle using only DICOM data

- **Author:** ZFTurbo
- **Date:** 2016-03-15T18:46:46.600Z
- **Topic ID:** 19541
- **URL:** https://www.kaggle.com/competitions/second-annual-data-science-bowl/discussion/19541

**GitHub links found:**
- https://github.com/ZFTurbo/KAGGLE_DSB2

---

The main idea of finding left ventricle is following:

- SAX, 2CH and 4CH views contains left ventricle 
- 2CH perpendicular to SAX and 4CH perpendicular to SAX 
- 2CH and 4CH planes form an angle as well

We only need to find the point, where all planes intersect – this will be the point where left ventricle is located. And we have all the data for this task in DICOM file. We need the following:

**ImageOrientationPatient** – all the data to construct 3D-plane

**ImagePositionPatient** – point defining left-top pixel of image on 3D-plane

**PixelSpacing** – pixel scale

**Rows**, **Cols** – number of rows and cols in image

Find line segment of 2CH intersection with SAX. Project it on SAX-plane. The same for 4CH. Next, find the place where these projection lines are intersected on 2D image. 

![][1]
![][2]

The same way it can be used for 2CH and 4CH analysis.

![][3]

Code: https://github.com/ZFTurbo/KAGGLE_DSB2/blob/master/find_ventricle_location.py


[1]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/3916/1_sax_57.jpg
[2]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/3917/4_sax_6.jpg
[3]: https://www.kaggle.com/blobs/download/forum-message-attachment-files/3918/1.jpg