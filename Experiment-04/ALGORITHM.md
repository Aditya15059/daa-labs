# Experiment 04 — Strassen Matrix Multiplication

1. Define matrix addition and subtraction.
2. Split each matrix into four equal quadrants.
3. If matrix size is 1, multiply the two scalar values.
4. Recursively compute:
   - M1=(A11+A22)(B11+B22)
   - M2=(A21+A22)B11
   - M3=A11(B12-B22)
   - M4=A22(B21-B11)
   - M5=(A11+A12)B22
   - M6=(A21-A11)(B11+B12)
   - M7=(A12-A22)(B21+B22)
5. Combine: C11=M1+M4-M5+M7; C12=M3+M5; C21=M2+M4; C22=M1-M2+M3+M6.
6. Join the quadrants and print the result.

Sample product:
[27, 27, 37, 17]
[51, 56, 71, 32]
[24, 63, 46, 60]
[33, 35, 49, 44]

Time complexity: O(n^2.81). This implementation expects square matrix sizes that are powers of two.
