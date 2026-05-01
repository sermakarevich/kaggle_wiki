# Santa Gift Matching Challenge (2017)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** combinatorial_optimization · **Prize:** $25,000 · **Teams:** 428

This competition required solving a combinatorial assignment problem to maximize a complex happiness score by matching gifts to recipients. Winning approaches bypassed traditional machine learning, focusing instead on mathematical optimization techniques like min-cost flow formulations, branch-and-bound, and local search heuristics. The most critical insight was modeling the entire problem as a constrained graph optimization task rather than a standard predictive classification problem.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [combinatorial_optimization](../../by_domain/combinatorial_optimization.md) · [2017](../../by_year/2017.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This competition centered on a combinatorial assignment problem where traditional machine learning was largely bypassed in favor of mathematical optimization and algorithmic search. Top solutions converged on min-cost flow formulations, leveraging relaxed problem baselines, branch-and-bound pruning, and beam search strategies to efficiently navigate the solution space and approximate complex scoring functions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_gaborfodor-improve-with-the-hungarian-method-0-9375](notebooks/votes_02_gaborfodor-improve-with-the-hungarian-method-0-9375/improve-with-the-hungarian-method-0-9375.ipynb)

The community's top-voted notebooks focus on combinatorial optimization and deterministic heuristics for a gift assignment problem, largely bypassing traditional machine learning architectures. They cover constraint-aware greedy baselines, post-processing local search and Hungarian algorithm optimizations, min-cost max-flow graph formulations, and custom metric implementations. Feature engineering is limited to preference scaling and normalization, while the primary emphasis remains on algorithmic efficiency and hard constraint enforcement.
