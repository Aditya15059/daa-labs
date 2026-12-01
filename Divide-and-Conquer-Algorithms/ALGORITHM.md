# Experiment 03 — Binary Search, Merge Sort and Quick Sort

## Binary Search
1. Requires a sorted list.
2. Find the middle index.
3. If middle value equals key, return the index.
4. If key is smaller, search left half; otherwise search right half.
5. Return -1 when the search range is empty.

## Merge Sort
1. Divide the list into halves until each part has at most one element.
2. Recursively sort both halves.
3. Merge them by repeatedly taking the smaller front element.
4. Append any remaining elements.

## Quick Sort
1. Select the last element as pivot.
2. Move values <= pivot to its left.
3. Place pivot in its final position.
4. Recursively sort left and right partitions.

Sample sorted list: [11, 12, 22, 25, 47, 64, 90]. Binary Search finds 47 at index 4 and not 30.
Complexity: Binary Search O(log n); Merge Sort O(n log n); Quick Sort average O(n log n), worst O(n^2).
