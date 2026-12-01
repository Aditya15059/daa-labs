# Experiment 09 — Graph Adjacency Matrix

1. Read the number of vertices and list of edges.
2. Create an n by n matrix filled with zeroes.
3. For each edge (u,v), set matrix[u][v] to 1.
4. For an undirected graph, also set matrix[v][u] to 1.
5. Print the adjacency matrix.
6. In an undirected graph, a vertex degree is the sum of its row.
7. In a directed graph, out-degree is the row sum and in-degree is the column sum.
8. Check edge (u,v) by testing matrix[u][v] == 1.

Sample undirected degrees: 2, 3, 2, 3, 2.
Complexity: O(V^2) space; O(1) edge lookup.
