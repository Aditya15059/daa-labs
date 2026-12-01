# Experiment 08 — Minimum Cost Spanning Tree

## Kruskal
1. Sort edges by increasing weight.
2. Initially put every vertex in a separate set.
3. Visit edges in sorted order.
4. Add an edge only if its endpoints belong to different sets.
5. Union those sets; skip edges that would create a cycle.
6. Stop after V-1 edges.

## Prim
1. Start at vertex 0.
2. Set its key to 0 and all other keys to infinity.
3. Repeatedly choose the unvisited vertex with minimum key.
4. Add it to the tree and update keys of adjacent unvisited vertices.
5. Print the V-1 selected edges and total weight.

Both algorithms produce minimum total cost 22 for the sample graph.
Complexity: Kruskal O(E log E); Prim with adjacency matrix O(V^2).
