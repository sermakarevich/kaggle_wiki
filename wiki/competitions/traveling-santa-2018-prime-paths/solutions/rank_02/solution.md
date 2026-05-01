# Our solution for 2nd place

- **Author:** Vladimir Boza
- **Date:** 2019-01-10T23:59:34.570Z
- **Topic ID:** 77250
- **URL:** https://www.kaggle.com/competitions/traveling-santa-2018-prime-paths/discussion/77250

**GitHub links found:**
- https://github.com/rtinos/gpx2
- https://github.com/usamec/kaggle2018

---

# TLDR

LKH for TSP, then fine tuning using custom Lin-Kerninghan implementation on way too many cores.
Important things:

* non-sequential moves (especially 4-opt) are super important and make difference between 15152xx and 1514xxx teritory
* do not optimize 10% right after LKH, but first optimize using lower penalty. In the end our schedule was like 1%, 2%, .., 9%, 10%.
* after escaping local minima with kick and optimizing do not just compare result with best, but merge it with best (replace segments in best).

# Long story

## LKH
Nothing special here, we used some random settings from internet and runned for a long time (couple days). Ended up around 1502611.8 pure score. In retrospect we could push a little more here amd play with parameters.
We also used candidates from LKH in further optimization.
(We also used pi values, but they did not bring any significant edge). 

## Finetuning
Custom solution written in Rust. Centered around standard LK move idea - remove/add k edges.

### Move evaluation
Since there will be much more tries than successful moves, we opted for solution which gives us O(k) move evaluation and O(n) move execution (k - number of exchanged edges, n - tour length). 
This can be done using simple prefix sums for penalties (calculated for each possible offset and also  for possible reversals).

### Move finding
Standard LK moves. We relied on random selection a lot. Start with random edge from tour. Remove it. Then pick vertex from that edge and pick random candidate, add that edge to tour. Removed edge there, ... at some point close the loop. 
It is important to limit change to the base TSP length there. We usually limit it to 2 or 3.  (We also do it during move finding similarly to LKH). 

**Super important**: When we find a move, which breaks tour into several cycles we try to patch it and make nonsequential move. We mainly patch case with 2 cycles.
Patching is easy, you just test each vertex on nonmain cycle and try to join it with main cycle using some candidate edge from that vertex. Patching more cycles is similar but recursive. Also patching more than 2 cycles did not bring very significant improvement.

### Escaping local optima
We use kick to get our from local optima, where it is hard to find a good move.
We had two types of kicks:

* Make several 8-opt moves, which do not destroy path too much (each move can increase cost by at most 20). This was done globally on whole tour. Then optimize.
* We pick some rectangular region. Each move should begin with removing edge from the region. We altered the penalty (usually by brinding it up or down, we had several configurations), optimized for a bit and than optimized with regular penalty.

After optimizing we tried to merge the result with the best tour, which brings us to merging.

### Merging of tours
Given two tour we try to find segments of paths, which start and end with same vertex and have same sets of vertices in between. Then you can exchange segments between paths and find possibly better tour. 

We use a custom implementation of IPT (Iterative Partial Transcription, see Keld's LKH papers) which takes into the account penalty to merge the tours.
Our IPT implementation first tries to compress the paths by replacing vertices having the same neighbors in both tours with edges. A naive implementation would do this on a graph but we simply renumber cities so that tour 1 consists of cities 1,2.3,...n. One can then skip all vertices of Path 2 that have path2[i +-1 ] != i +- 1 (note: signs might be opposite if the segment was reversed). After that we simply go over all possible starts/ends, check whether the subset of vertices is the same (which is quite easy as subset on path 1 is just continuous range of numbers and so we just need to find min/max on path 2). Finally, given the subpaths with same vertices, we try to replace subpath from tour 1 into tour 2 and see whether it would improve the score.

### Multithreading
We run stuff using many threads (on 72 or 48 core machines). Usually some threads were devoted to finding moves, some were devoted to kicking and then optimizing the tour. 

### Penalty schedule
We found out, that optimizing with 10% penalty right away is not the best things. 
So we first optimize the tour with penalty 1%, then 2%, ... (there is different schedule in kernel, due to time constraints). We think that this schedule brings two possible things:

 * it keeps pure TSP cost lower for longer time 
 * it prefers to pick moves, which hit longer chunk of tour first

### Overall running time
Do not ask. Right now, we can produce something in 15141xy area in a day on 72 core machine.
Our best kernel ended with score 1514637. But we saw very big variation (from 1514637 to 15148xy) in results (even with same seeds, due to multithreading), so we assume, that there are multiple very different local optima.

## What did not work at all
* **(Integer) linear programming.** We could not find a good formulation.
We tried multiple formulations without success. We tried optimally solving 2x boxes of about 200-600 vertices using a variation of standard TSP formulations (but blown up to factor of 20 due to shifts+reverse), this doesn't seem work because subpaths out of the bounding box are too fixed into a local mininum and are hard to shift/reverse. We also tried recombination of two tours using ILP. Unfortunately, two runs can generate vastly different solutions which tend to have up to 30000 "diff" edges. Again, our attempts to optimize using ILP did not work there. In general, we believe our formulations of ILP would be able to solve (to optimality) subproblems of size of 100-200, unfortunately, this is too low to be of a practical usefulness given the time such optimization takes.
* **Reduction to ATSP.** Again, LKH did not want to talk to us after the reduction.

## What we (mostly me) think would work

Executing multiple moves at once. Sometimes one move can make cost higher, but combination of two or move moves, can improve the prime penalty. 
We tried listing of all moves up to some k and combining them, but it did not bring any significant improvements. I think, that some clever penalty aware approach would work here, but we could not find one.

## What we should have done differently

More restarts! We spend too much time on optimizing basically couple runs. We should try much more different starts.

## What made us angry

Anyone hiding their true score (especially Vindar). Shame, ding ding ding, shame, ding ding ding!

Rudolf prize should really change to motivate people to submit immediatelly. Or Santa competitions should also have some prediction part, so people are motivated to probe the leaderboard. Or go for pure kernel competition, where kernels are run on some different input than public one.

## What made us happy

Keld Helsgaun and William Cook :)
Also final push by "Random Travelling" team looked both scary and exciting.
