# Experiment 06 — 8 Queens using Backtracking

1. Store the queen's column for each row in a list.
2. Start at row 0 and try each column.
3. Check that no earlier queen shares the column or either diagonal.
4. If safe, place the queen and recursively process the next row.
5. After recursion, remove the queen and try another column.
6. When row reaches 8, count a complete solution.
7. Print the first solution and total number of solutions.

Expected total: 92 solutions.
