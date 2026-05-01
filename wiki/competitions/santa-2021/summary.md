# Santa 2021 - The Merry Movie Montage (2021)

**Modality:** tabular · **Task:** other · **Metric:** other · **Domain:** tv_programming · **Prize:** $25,000 · **Teams:** 867

This competition required minimizing total sequence length by optimally arranging permutations and wildcards to cover specific constraints, framing it as a complex combinatorial optimization puzzle. Winning solutions entirely bypassed machine learning, instead utilizing mathematical modeling, exact solvers, and advanced heuristic techniques. The critical insight was reframing the scheduling task as specialized routing problems, such as asymmetric or colored Traveling Salesman Problems, to guide solver optimization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [tv_programming](../../by_domain/tv_programming.md) · [2021](../../by_year/2021.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This competition centered on a combinatorial optimization problem involving superpermutations and wildcard characters, where the goal was to minimize total sequence length while satisfying strict coverage constraints. Winning approaches bypassed traditional machine learning entirely, relying instead on mathematical modeling, exact solver integration, and manual combinatorial puzzle-solving to strategically pack permutations and optimize wildcard placement.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-santa-2021-tsp-baseline-2500](notebooks/votes_01_cdeotte-santa-2021-tsp-baseline-2500/santa-2021-tsp-baseline-2500.ipynb)
- [votes_02_ryanholbrook-getting-started-with-santa-2021](notebooks/votes_02_ryanholbrook-getting-started-with-santa-2021/getting-started-with-santa-2021.ipynb)
- [votes_03_yosshi999-wildcard-postprocessing-using-dynamic-programming](notebooks/votes_03_yosshi999-wildcard-postprocessing-using-dynamic-programming/wildcard-postprocessing-using-dynamic-programming.ipynb)
- [votes_04_ks2019-santa-baseline-2481](notebooks/votes_04_ks2019-santa-baseline-2481/santa-baseline-2481.ipynb)
- [votes_05_ilialar-santa-2021-baseline-and-optimization-ideas](notebooks/votes_05_ilialar-santa-2021-baseline-and-optimization-ideas/santa-2021-baseline-and-optimization-ideas.ipynb)
- [votes_06_kostyaatarik-permutations-rebalancing](notebooks/votes_06_kostyaatarik-permutations-rebalancing/permutations-rebalancing.ipynb)
- [votes_07_kostyaatarik-colored-traveling-salesman-problem](notebooks/votes_07_kostyaatarik-colored-traveling-salesman-problem/colored-traveling-salesman-problem.ipynb)
- [votes_08_chaudharypriyanshu-st-21-a-perm-rebalancing-wildcard-optimization](notebooks/votes_08_chaudharypriyanshu-st-21-a-perm-rebalancing-wildcard-optimization/st-21-a-perm-rebalancing-wildcard-optimization.ipynb)
- [votes_09_xuxu1234-santa-ctsp-2](notebooks/votes_09_xuxu1234-santa-ctsp-2/santa-ctsp-2.ipynb)
- [votes_10_ulrich07-thanks-to-best-public-kernel](notebooks/votes_10_ulrich07-thanks-to-best-public-kernel/thanks-to-best-public-kernel.ipynb)

The top-voted notebooks for this competition exclusively focus on combinatorial optimization rather than machine learning, primarily reframing the scheduling task as asymmetric or colored Traveling Salesman Problems (TSP/CTSP) and multi-vehicle routing problems. Contributors consistently leverage heuristic solvers like LKH-3, dynamic programming for wildcard placement, and permutation rebalancing techniques to minimize maximum string lengths. The community emphasizes iterative post-processing, constraint relaxation, and solver parameter tuning over traditional data science pipelines.
