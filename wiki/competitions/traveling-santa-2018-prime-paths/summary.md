# Traveling Santa 2018 - Prime Paths (2018)

**Modality:** tabular · **Task:** other · **Metric:** other · **Domain:** route_optimization · **Prize:** $25,000 · **Teams:** 1,866

This competition required solving a complex Traveling Salesperson Problem variant involving prime city constraints and penalties. Winning solutions relied exclusively on advanced heuristic optimization, starting with LKH initialization and iteratively applying higher-order k-opt moves and genetic algorithms. The critical technical insight was the necessity of dynamic penalty management and leveraging distributed computing to effectively explore the vast solution space.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [other](../../by_task/other.md) · [other](../../by_metric/other.md) · [route_optimization](../../by_domain/route_optimization.md) · [2018](../../by_year/2018.md)
**Models:** [other](../../by_model_family/other.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_xx_74737](solutions/rank_xx_74737/solution.md)

This competition focused on optimizing a Traveling Salesperson Problem variant with prime cities and penalty constraints, where top solutions relied entirely on heuristic optimization rather than machine learning. Winning approaches universally started with LKH initialization and progressively applied advanced local search, higher-order k-opt moves, and genetic crossover algorithms to escape local optima. Success heavily depended on dynamic penalty management, targeted segment optimization, and leveraging heavy multithreading or distributed computing to explore the solution space.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_wcukierski-concorde-solver](notebooks/votes_01_wcukierski-concorde-solver/concorde-solver.ipynb)
- [votes_02_seshadrikolluri-understanding-the-problem-and-some-sample-paths](notebooks/votes_02_seshadrikolluri-understanding-the-problem-and-some-sample-paths/understanding-the-problem-and-some-sample-paths.ipynb)
- [votes_03_blacksix-dp-shuffle](notebooks/votes_03_blacksix-dp-shuffle/dp-shuffle.ipynb)
- [votes_04_blacksix-concorde-for-5-min](notebooks/votes_04_blacksix-concorde-for-5-min/concorde-for-5-min.ipynb)
- [votes_05_ashishpatel26-genetic-algorithm-for-beginner-to-advance](notebooks/votes_05_ashishpatel26-genetic-algorithm-for-beginner-to-advance/genetic-algorithm-for-beginner-to-advance.ipynb)
- [votes_06_blacksix-concorde-for-5-hours](notebooks/votes_06_blacksix-concorde-for-5-hours/concorde-for-5-hours.ipynb)
- [votes_07_kostyaatarik-not-a-3-and-3-halves-opt](notebooks/votes_07_kostyaatarik-not-a-3-and-3-halves-opt/not-a-3-and-3-halves-opt.ipynb)
- [votes_08_jsaguiar-lkh-solver](notebooks/votes_08_jsaguiar-lkh-solver/lkh-solver.ipynb)
- [votes_09_kostyaatarik-close-ends-chunks-optimization-aka-2-opt](notebooks/votes_09_kostyaatarik-close-ends-chunks-optimization-aka-2-opt/close-ends-chunks-optimization-aka-2-opt.ipynb)
- [votes_10_jpmiller-google-or-tools-w-clusters](notebooks/votes_10_jpmiller-google-or-tools-w-clusters/google-or-tools-w-clusters.ipynb)

The top-voted notebooks primarily focus on combinatorial optimization and heuristic routing for the Traveling Santa/TSP competition, leveraging specialized solvers like Concorde and LKH, dynamic programming, and genetic algorithms. They emphasize spatial partitioning, precision scaling for distance metrics, and post-processing local search techniques to navigate prime-number penalties and geographic clustering.
