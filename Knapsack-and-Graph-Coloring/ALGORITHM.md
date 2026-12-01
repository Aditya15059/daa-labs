# Experiment 05 — Knapsack and Graph Coloring

## 0/1 Knapsack (Dynamic Programming)
1. Create a table with n+1 rows and W+1 columns.
2. For each item and capacity, compare taking the item with not taking it.
3. If the item is too heavy, copy the previous row's value.
4. The optimum is the bottom-right table value.
5. Trace backwards to identify selected items.

## Graph Coloring (Backtracking)
1. Represent the graph using an adjacency matrix.
2. Process vertices one at a time.
3. Try colors 1 through m.
4. A color is safe if no adjacent vertex has it.
5. Assign a safe color and recurse.
6. If later assignment fails, reset the color and try another.
7. Success occurs when all vertices are assigned.

Sample: Knapsack maximum value 190 using items 2 and 3; sample graph is colored using 3 colors.
Complexity: Knapsack O(nW); graph coloring worst case O(m^n).
