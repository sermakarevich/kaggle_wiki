# [Solution] Solving Permutation Puzzles with A* Search Algorithm and Timeout

- **Author:** Ren-Di Wu
- **Date:** 2023-12-19T11:59:01.350Z
- **Topic ID:** 462317
- **URL:** https://www.kaggle.com/competitions/santa-2023/discussion/462317
---

# The first post of the solution, I guess?

Permutation puzzles, like the Rubik's Cube, are fascinating yet complex challenges. In this post, we'll explore how to solve these puzzles using the A* search algorithm, enhanced with a timeout feature for practicality.

![](https://www.googleapis.com/download/storage/v1/b/kaggle-forum-message-attachments/o/inbox%2F13782208%2F0bea1b73382da6afdec964c793a7209b%2FAstar_progress_animation.gif?generation=1703167759121031&alt=media)
*Image from wiki*

#### Understanding the Puzzle and the Goal

A permutation puzzle typically consists of a set of elements (often colors) arranged in a specific order. The goal is to rearrange these elements into a desired goal state using a set of allowed moves. Each move represents a permutation of elements.

#### Heuristic Function

A critical component of the A* algorithm is the heuristic function, which estimates the cost to reach the goal from the current state. For our puzzle, we use a simple yet effective heuristic:

```python
def heuristic(state, goal_state):
    return sum(s != g for s, g in zip(state, goal_state))
```

This function counts the number of mismatched elements between the current state and the goal state.

#### Implementing A* Search with Timeout

The A* algorithm is a popular choice for pathfinding and graph traversal. We've implemented it with a timeout to ensure it doesn't run indefinitely on complex puzzles:

```python
import heapq
import time

def a_star_search_with_timeout(initial_state, goal_state, allowed_moves, timeout=300):
    start_time = time.time()
    open_set = []
    heapq.heappush(open_set, (0, initial_state, []))

    closed_set = set()

    while open_set:
        if time.time() - start_time > timeout:
            return None

        _, current_state, path = heapq.heappop(open_set)

        if current_state == goal_state:
            return path

        closed_set.add(tuple(current_state))

        for move_name, move in allowed_moves.items():
            for inverse in [False, True]:
                new_state = apply_move(current_state, move, inverse)
                if tuple(new_state) not in closed_set:
                    priority = len(path) + 1 + heuristic(new_state, goal_state)
                    heapq.heappush(open_set, (priority, new_state, path + [(move_name, inverse)]))
```

This implementation considers both the move and its inverse, expanding the search space for potential solutions.

#### Conclusion

Using the A* algorithm with a heuristic based on mismatched elements proves efficient for solving the first 30 puzzles in our test set. However, beyond this point, the space complexity of the algorithm increases significantly. This indicates a need for further optimization to maintain efficiency on larger and more complex puzzles.

While effective for a range of puzzles, the algorithm's performance highlights the balance between search efficiency and computational resources, especially as puzzle complexity scales. Future enhancements might include more sophisticated heuristics or hybrid approaches that better manage space complexity for larger puzzles. This makes our current solution a stepping stone towards more advanced puzzle-solving algorithms, offering insights into both the potential and limitations of heuristic-based search methods.

#### References

For a deeper dive into the implementation details and to see the algorithm in action, check out my comprehensive notebook on Kaggle: 
[A* Algorithm - Polytope Permutation](https://www.kaggle.com/code/whats2000/a-star-algorithm-polytope-permutation/notebook). 

This notebook provides a step-by-step guide to the algorithm, along with practical insights and optimizations.

*This post is assisted in editing and translating by GPT-4!*