# Santa's Stolen Sleigh (2015)

**Modality:** tabular · **Task:** other · **Metric:** other · **Domain:** logistics_optimization · **Prize:** $20,000 · **Teams:** 1,126

This competition required solving a large-scale combinatorial assignment and logistics routing problem to minimize a custom distance-based score. Winning solutions bypassed traditional machine learning, instead relying on custom heuristic optimization pipelines utilizing techniques like Simulated Annealing and Beam Search. The most critical insight is that success hinges on developing efficient, problem-specific search algorithms and leveraging spatial discretization rather than complex predictive models.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [logistics_optimization](../../by_domain/logistics_optimization.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_18313](solutions/rank_xx_18313/solution.md)

This competition centered on a large-scale combinatorial assignment and logistics routing problem, where the objective was to optimally assign gifts to trips while minimizing a custom distance-based score. Winning approaches entirely eschewed traditional machine learning in favor of custom heuristic optimization pipelines, heavily leveraging Simulated Annealing, Beam Search, and iterative greedy/random search strategies. Success depended on meticulous parameter tuning, strategic trip splitting, and parallelized C++ implementations to navigate the solution space efficiently.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks for this competition focus primarily on utility implementations, spatial exploratory data analysis, and heuristic baselines for capacity-constrained routing problems. Rather than employing machine learning models, the community emphasizes grid-based spatial binning, greedy trip assignment, and lightweight local search optimizations to minimize distance-weighted travel costs. These approaches highlight how problem-specific constraints and spatial discretization can yield strong, interpretable solutions without complex architectures.
