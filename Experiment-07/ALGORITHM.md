# Experiment 07 — Traveling Salesperson (Held-Karp DP)

1. Store city-to-city distances in a matrix.
2. Use a bitmask to represent the visited cities.
3. Let dp[mask][i] be the minimum cost from city 0 through mask, ending at city i.
4. Initialize all states to infinity except dp[1][0]=0.
5. Extend each reachable state to every unvisited city and update the minimum cost.
6. Store parent cities for route reconstruction.
7. Add the return trip to city 0 and select the minimum total cost.
8. Reconstruct and print the tour.

Sample optimal tour: 1 -> 5 -> 3 -> 4 -> 2 -> 1; cost 65.
Complexity: O(n^2 * 2^n) time and O(n * 2^n) space.
