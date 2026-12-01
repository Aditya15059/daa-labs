# Experiment 02 — Tower of Hanoi

1. Name the rods Source, Auxiliary, and Destination.
2. If n is 1, move the disk directly from Source to Destination.
3. Recursively move n-1 disks from Source to Auxiliary using Destination.
4. Move disk n from Source to Destination.
5. Recursively move n-1 disks from Auxiliary to Destination using Source.
6. Count every move. For n=4, verify 2^4-1 = 15 moves.
Time complexity: O(2^n).
