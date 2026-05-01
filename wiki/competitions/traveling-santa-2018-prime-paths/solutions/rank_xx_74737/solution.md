# Two-pronged approach for Bronze/Silver

- **Author:** JohnM
- **Date:** 2018-12-14T21:36:08.767Z
- **Topic ID:** 74737
- **URL:** https://www.kaggle.com/competitions/traveling-santa-2018-prime-paths/discussion/74737
---

My current approach has two parts: 

 1. Find the shortest tour overall with a fast TSP solver (no penalties).
 2. Identify specific portions of the tour where penalties are highest and optimize those areas separately using custom code. 

Ben Nye says something similar [in this discussion](https://www.kaggle.com/c/traveling-santa-2018-prime-paths/discussion/74648#438801). 

So far I've been using graphical methods to find the opportunity areas. Here are plots showing that many cities toward the end of the tour, in the lower left corner of the grid, have long edges with high penalties.

<img src="https://imgur.com/yeAHwk1.png">
<img src="https://imgur.com/zTzMfo6.png">
