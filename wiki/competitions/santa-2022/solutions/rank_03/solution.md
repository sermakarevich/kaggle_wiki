# 3rd place solution

- **Author:** Rafbill
- **Date:** 2023-01-18T17:14:29Z
- **Topic ID:** 379214
- **URL:** https://www.kaggle.com/competitions/santa-2022/discussion/379214

**GitHub links found:**
- https://github.com/senshineL/GA-EAX-restart

---

Thanks to the organizers for this competition, and congratulations to the Newtonians for winning !

## Constraints

Not every tour can be lifted to a valid solution. In the end, I identified some necessary constraints, which turned out to be sufficient for getting the best known score, without paying any reconfiguration cost higher than the distance between the two positions.

1. Starting from the initial configuration `64 0;-32 0;-16 0;-8 0;-4 0;-2 0;-1 0;-1 0`, it is only possible to move in the y-direction. More generally, it is only possible to reach a position (x,y) if at least ceil(x/2) moves in the y-direction. Furthermore it is not possible to reach a position (x,y) with x < 0 unless the larger arm has already reached the angle (64,64) or (64,-64).

2. It is not possible to directly go from (-127, -127) to (-127, 127), and similarly for the other three edges.

3. It is not possible to visit all four quadrants too fast, because the outer arm has to move at least 128 units in one direction.

## Finding a good constrained tour

For finding a good tour satisfying the constraints, I used [GA-EAX-restart](https://github.com/senshineL/GA-EAX-restart), modified with a penalty function that would enforce the constraints. Depending on the population size and luck, this method gives tours with scores in the 74076.x range. I was quite surprised, this is the first time that I see a genetic algorithm being useful.

I also tried to use LKH-3 with a penalty function, without much success.

## Improving the tour

In order to improve the tours obtained from GA-EAX, I used LKH-2, partitioning the problem into subproblems using Rohes' method. Fixing some edges near the starting position ensures that LKH only searches for improved tours that satisfy the constraints. I implemented the Distance_SPECIAL function in LKH to compute the distances, for some reason LKH was much slower when including the edge weights in the tsp file, even after reading the file and preprocessing the problem.

This quickly gave a solution with score 74075.77713. After the top two teams had submitted their solutions with a score of 74075.70654, I noticed that (74075.77713 - 74075.70654) is very close to 18/255, meaning I knew that the only difference between that solution and the top solution was the color cost. 

Indeed I was able to find three improvements of the color cost by 6/255 and reached the best known score.

I wrote a tool that would highlight the differences between two tours. This tool was very useful to compare different tours and identify where improvements were likely to be found.

Here are the differences between a tour of length 74075.77713 and a tour of length 74075.70654. The three improvements are located:
- At the center and including the yellow bauble. 
- At the bottom, there was a better position for the edges that were necessary to enforce the second constraint.
- Near the snowman. This improvement was very hard to find, presumably because most edges around this zone have a very small cost.

![Image highlighting the differences between a tour of length 74075.77713 and a tour of length 74075.70654](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F396230%2Fae164260d18ee8e400836ce78362818a%2FScreenshot%20from%202023-01-18%2017-28-40.png?generation=1674060829539493&alt=media)

## Lifting a tour to a solution

For constructing a solution from a tour satisfying the constraints, I used beam search. I maintain a set of configurations that reach the correct position. At every step, I generate all configurations reachable from the current configurations, and keep at most W of them for every possible angle of the larger arm. It is important to index by the position of the larger arm, because it is often required that it moves fast enough.) I used W=1000 for positions (x,y) within $L_\infty$ distance 16 from the origin, and W=20 for other positions.