# Santa 2022 - The Christmas Card Conundrum (2022)

**Modality:** other · **Task:** other · **Metric:** custom · **Domain:** optimization · **Prize:** $50,000 · **Teams:** 874

The Santa 2022 competition required optimizing a robotic arm's painting path by solving a complex, constrained optimization problem. Winning solutions decomposed the task into image-space TSP and configuration-space kinematic stages, utilizing hybrid metaheuristics and custom constraint penalties. The critical technical insight was the reliance on deterministic combinatorial optimization techniques, such as 2-opt local search and path compression, accelerated by Numba and GPU parallelization.

---

**Tags:** [other](../../by_modality/other.md) · [other](../../by_task/other.md) · [custom](../../by_metric/custom.md) · [optimization](../../by_domain/optimization.md) · [2022](../../by_year/2022.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)

The Santa 2022 competition required optimizing a robotic arm's painting path, which top solutions approached by decomposing the problem into an image-space Traveling Salesperson Problem (TSP) and a configuration-space kinematic lifting stage. Winning pipelines consistently combined custom constraint penalties, hybrid metaheuristics (like GA-EAX and LKH), and efficient search algorithms (Beam Search/Dynamic Programming) to navigate complex mechanical limits and floating-point precision issues.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-getting-started-with-santa-2022](notebooks/votes_01_ryanholbrook-getting-started-with-santa-2022/getting-started-with-santa-2022.ipynb)
- [votes_02_crodoc-82409-improved-baseline-santa-2022](notebooks/votes_02_crodoc-82409-improved-baseline-santa-2022/82409-improved-baseline-santa-2022.ipynb)
- [votes_03_ambrosm-santa22-local-optimization](notebooks/votes_03_ambrosm-santa22-local-optimization/santa22-local-optimization.ipynb)
- [votes_04_hocop1-baseline-but-faster](notebooks/votes_04_hocop1-baseline-but-faster/baseline-but-faster.ipynb)
- [votes_05_cnumber-lower-bound-using-minimum-spanning-tree](notebooks/votes_05_cnumber-lower-bound-using-minimum-spanning-tree/lower-bound-using-minimum-spanning-tree.ipynb)
- [votes_06_sgreiner-pixel-travel-map-removing-duplicates](notebooks/votes_06_sgreiner-pixel-travel-map-removing-duplicates/pixel-travel-map-removing-duplicates.ipynb)
- [votes_07_oxzplvifi-pixel-travel-map](notebooks/votes_07_oxzplvifi-pixel-travel-map/pixel-travel-map.ipynb)
- [votes_08_asalhi-tsp-cost-function-start-compress-path-split](notebooks/votes_08_asalhi-tsp-cost-function-start-compress-path-split/tsp-cost-function-start-compress-path-split.ipynb)
- [votes_09_calvchen-more-rotate-and-more-constaint](notebooks/votes_09_calvchen-more-rotate-and-more-constaint/more-rotate-and-more-constaint.ipynb)
- [votes_10_habedi-local-search-with-gpu-parallelization](notebooks/votes_10_habedi-local-search-with-gpu-parallelization/local-search-with-gpu-parallelization.ipynb)

The top-voted notebooks for the Santa 2022 competition focus almost exclusively on deterministic heuristic pathfinding, geometric optimization, and algorithmic acceleration rather than traditional machine learning or EDA. They collectively demonstrate how to model robotic arm kinematics, apply greedy traversal strategies with path compression, and leverage Numba/GPU parallelization to accelerate cost function evaluations. The community's approach emphasizes combinatorial optimization techniques like 2-opt local search, Minimum Spanning Trees, and coordinate-space transformations to minimize reconfiguration and color costs.
