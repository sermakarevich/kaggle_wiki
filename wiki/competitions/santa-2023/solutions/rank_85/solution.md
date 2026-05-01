# [85th place] Group of Order 5

- **Author:** John Mitchell
- **Date:** 2024-02-01T20:05:29.387Z
- **Topic ID:** 472703
- **URL:** https://www.kaggle.com/competitions/santa-2023/discussion/472703

**GitHub links found:**
- https://github.com/forestagostinelli/DeepCubeA

---

Firstly, many thanks to the organisers. This was a wonderfully designed competition, with its 398 separate puzzles ensuring that there was minimal risk of a fully optimal score being quickly reached and therefore retaining jeopardy throughout. Worth waiting for, if you remember those uncertain "is Santa 23 happening" days before Christmas.

I need to thank our utterly amazing team [@annafabris](https://www.kaggle.com/annafabris),  [@victorfernandezalbor](https://www.kaggle.com/victorfernandezalbor), [@shitovvladimir](https://www.kaggle.com/shitovvladimir) and [@alexandervc](https://www.kaggle.com/alexandervc), who performed awesomely and worked tirelessly throughout. The standard in this competition was really high, and we were all amazed by the scores at the top of the leaderboard, with the two leaders jostling for position lap-by-lap, and regularly overtaking one another before losing the place again. The scores went significantly lower than where I would have anticipated finding the optimum – and 53770 seems like a score from a different planet.

Our team brought together complementary skills in mathematics, coding and science, and were always committed to trying a variety of approaches. Alexander and Victor worked very hard on the ML aspects, but since Alexander has discussed that [in detail](https://www.kaggle.com/competitions/santa-2023/discussion/472594) I will refrain from duplication. The ML approach gave us a number of good solves of globe_2/6 and globe_3/4 puzzles, though unfortunately we weren’t able to get it working  well enough to crack the larger puzzles.

Vladimir produced sterling work on some of the more challenging cubes, particularly the N0, N1 … variety, and also applied his group theory expertise to build us a souped-up version of his public optimization notebook. Anna displayed amazing skills in improving existing solutions by various means, becoming our hill climbing wrangler. Anna’s expertise here became very important, as cutting down the length of the (reversed) scrambling pathways in the sample solution was the best option left to us for most of the bigger puzzles.

I concentrated mostly on wreaths, developing a protocol of building a multi-part trajectory from a number of A-star runs. For this, I used the “number of wildcards” parameter as a “reaction coordinate”, with each successive A-star run along the pathway aiming to “solve” the puzzle up to a decreasing number of (fake) wildcards. This was generally a useful approach for puzzles in approximately the 40-200 size range. I got a globe_1/8 proof of concept before running out of time. I also spent a lot of effort ensuring that all our best solutions, plus the top public ones, made it into one ensemble, and also maintaining the ongoing scorecard.

Although we finished down in 86th place, our submission scoring 683920 had 15 single-puzzle wins against 1st place, 36 versus 2nd place, 12 compared to 4th place and 17 over 17th place, as per @solverworld’s [notebook](https://www.kaggle.com/code/solverworld/compare-your-submission-to-the-best). This includes one puzzle, cube_3/3/3 #104, where we beat all of them.

As a computational chemist, I see a useful analogy with statistical thermodynamics. The underlying permutations are like microstates with the observable “which colour is where” states behaving like macrostates; there are typically many permutations corresponding to the same observed state. This is a limitation of those approaches that find sets of moves corresponding to identical permutations; identifying these is of some use, but doesn’t address the degeneracy arising from the many-states-per-permutation property of most puzzles.

Finally, if there were a leaderboard for most submissions, we’d be in third place with a mighty 246 of the things. Just as well that overfitting isn’t a thing in this competition. For anyone interested, our best submission file and scorecard are in [this dataset](https://www.kaggle.com/datasets/jbomitchell/santa-2023-public-files), both indicated by the number 683920, our score.