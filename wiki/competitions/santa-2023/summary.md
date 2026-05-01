# Santa 2023 - The Polytope Permutation Puzzle (2023)

**Modality:** tabular · **Task:** other · **Metric:** other · **Domain:** combinatorial_optimization · **Prize:** $50,000 · **Teams:** 1,054

The Santa 2023 competition required optimizing move sequences for complex state-space puzzles using combinatorial search and algebraic methods. Winning solutions heavily utilized algorithms like A* and BFS, combined with group theory techniques such as commutator analysis and parity constraints. The most critical insight was the successful application of permutation algebra and state-space compression to efficiently navigate complex state transitions, largely bypassing traditional machine learning approaches.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [combinatorial_optimization](../../by_domain/combinatorial_optimization.md) · [2023](../../by_year/2023.md)
**Models:** [other](../../by_model_family/other.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_85](solutions/rank_85/solution.md)
- [rank_xx_462317](solutions/rank_xx_462317/solution.md)
- [rank_xx_463683](solutions/rank_xx_463683/solution.md)

This Santa 2023 permutation puzzle competition focused on optimizing move sequences for complex state-space puzzles like cubes, globes, and wreaths. Winning approaches largely eschewed traditional machine learning in favor of combinatorial search algorithms (A*, BFS, bidirectional BFS), algebraic group theory techniques (commutators, parity constraints), and heuristic optimizations (knapsack, TSP, hill climbing). A few solutions leveraged constraint programming for specific low-state-space variants, while successful pipelines emphasized iterative move cancellation, pseudo-state collapsing, and strategic ensembling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-getting-started-with-santa-2023](notebooks/votes_01_ryanholbrook-getting-started-with-santa-2023/getting-started-with-santa-2023.ipynb)
- [votes_02_seanbearden-solve-all-nxnxn-cubes-w-traditional-solution-state](notebooks/votes_02_seanbearden-solve-all-nxnxn-cubes-w-traditional-solution-state/solve-all-nxnxn-cubes-w-traditional-solution-state.ipynb)
- [votes_03_jazivxt-using-rcube-solver](notebooks/votes_03_jazivxt-using-rcube-solver/using-rcube-solver.ipynb)
- [votes_04_whats2000-a-star-algorithm-polytope-permutation](notebooks/votes_04_whats2000-a-star-algorithm-polytope-permutation/a-star-algorithm-polytope-permutation.ipynb)
- [votes_05_jazivxt-wayfinder](notebooks/votes_05_jazivxt-wayfinder/wayfinder.ipynb)
- [votes_06_shitovvladimir-optimize-any-solution-with-group-theory-approach](notebooks/votes_06_shitovvladimir-optimize-any-solution-with-group-theory-approach/optimize-any-solution-with-group-theory-approach.ipynb)
- [votes_07_metric-santa-2023-metric](notebooks/votes_07_metric-santa-2023-metric/santa-2023-metric.ipynb)
- [votes_08_crodoc-greedy-improvement-of-valid-solutions](notebooks/votes_08_crodoc-greedy-improvement-of-valid-solutions/greedy-improvement-of-valid-solutions.ipynb)
- [votes_09_paulorzp-magic-cube-utilities](notebooks/votes_09_paulorzp-magic-cube-utilities/magic-cube-utilities.ipynb)
- [votes_10_jazivxt-so23-collective-benchmarks](notebooks/votes_10_jazivxt-so23-collective-benchmarks/so23-collective-benchmarks.ipynb)

The community's top-voted notebooks for the Santa 2023 competition focus heavily on combinatorial puzzle solving, emphasizing algorithmic search (A*, greedy, tolerance-based sampling), external solver integration (Kociemba, RCube), and algebraic/group theory optimizations to minimize move sequences. Rather than traditional machine learning or EDA, the solutions leverage permutation algebra, state-space compression, and collective baseline ensembling to efficiently navigate complex state transitions.
