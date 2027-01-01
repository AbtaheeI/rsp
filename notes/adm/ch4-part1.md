# ADM Chapter 4, sections 4.1 to 4.4

## Why sorting gets a chapter

You'll nearly always use a built-in sort. The point is what sorting lets you do, and the ideas behind each algorithm: heapsort (a good data structure), mergesort (divide and conquer), quicksort (randomness).

## 4.1 Applications of sorting

Fast sorts are O(n log n), simple ones O(n²). At n = 100,000: about 1.7 million steps vs 2.5 billion.

After sorting:

| Problem | How | Cost after sorting |
|---|---|---|
| Is x in here? | binary search | O(log n) |
| Closest pair | they're neighbours | O(n) |
| Duplicates | they're neighbours | O(n) |
| Most common value | equal values are grouped, count each run | O(n) |
| Median / kth biggest | go to that position | O(1) |

**Do two sets share an item?** (m small, n big) Sort the **small** one and binary search it for each item in the big one: O((n + m) log m). A hash table is expected O(n + m).

**Sorting or hashing?** Hashing is as good or better for lookup, duplicates and most common. It can't do closest pair, median or convex hull, because it throws away order.

Duplicates with tight memory: sort in place and compare neighbours. Slower than a set, but almost no extra memory.

## 4.2 Pragmatics

- **Key** = what you sort by. **Record** = the whole row, which moves with it
- **Stable** = ties stay in their original order. Few fast sorts are naturally stable. Any sort can be made stable by using the original position as a second key
- Lots of equal keys can make a careless quicksort O(n²)
- **Comparison function** = tells the sort which of two items goes first
- Python: `sorted()` and `.sort()` are stable. `sorted(people, key=lambda p: (-p[1], p[0]))` = score high to low, then name

## 4.3 Heapsort

**Selection sort:** take out the smallest, n times. Finding it costs O(n), so O(n²) in total.

Keep the steps, swap the list for a heap, and each round is O(log n). That's **heapsort, O(n log n)**.

A **priority queue** is the job (insert, find-min, delete-min). A **heap** is one way to build it.

### 4.3.1 Heaps

Min-heap: every parent ≤ its children. So the smallest is always at the top.

Left and right mean nothing. It's only **half-organised**: tidy enough to find the min straight away, loose enough to be cheap to maintain.

| | Find min | Add |
|---|---|---|
| Unsorted list | O(n) | O(1) |
| **Heap** | **O(1)** | **O(log n)** |
| Sorted list | O(1) | O(n) |

**Stored in a plain list**, row by row. No pointers, because the position tells you who's connected:

```
        10
       /  \
     30    20          index:  0   1   2   3   4   5
    /  \   /           value: 10  30  20  50  40  70
  50   40 70
```

| | Python (from 0) | Book (from 1) |
|---|---|---|
| Left child | `2*i + 1` | `2k` |
| Right child | `2*i + 2` | `2k + 1` |
| Parent | `(i - 1) // 2` | `k // 2` |

- Only works with **no gaps**, so every row is full except the last, which fills from the left. Height is always about log n
- BSTs can't be stored this way, because they can be lopsided
- Finding any value other than the min is O(n)

| | BST | Min-heap |
|---|---|---|
| Rule | left < node < right | parent ≤ children |
| Find min | O(h) | O(1) |
| Find anything | O(h) | O(n) |
| Lopsided? | can be | never |

### 4.3.2 Push: sift up

1. Put it at the end
2. While it's smaller than its parent, swap

The other child is always fine, because the new parent is smaller than the old one. O(log n).

Index 0 has no parent. `(0 - 1) // 2` is −1, which Python reads as the last item, so check `i > 0`.

### 4.3.3 Pop: sift down

1. Save the top
2. Move the last item to the top
3. While a child is smaller, swap with the **smaller** child

Why the smaller one: it becomes the parent of the other child. Swap with the bigger one and it sits above something smaller, and nothing goes back to fix it. O(log n).

At the bottom there can be two children, one (always the left) or none. Loop while there's a left child. Pick the smaller child first, **then** decide to swap or stop. Without the stop, `i` never changes and it loops forever.

### 4.3.4 Heapify: O(n)

Put everything in the list, then sift down every item that has children, from the **last one back to index 0**. Backwards, because sifting down needs everything below to be a heap already.

Pushing one at a time is O(n log n). Why this is O(n): most items are near the bottom.

| 15 items | Push: rows above | Heapify: rows below |
|---|---|---|
| top (1) | 0 | 3 |
| row 2 (2) | 2 | 4 |
| row 3 (4) | 8 | 4 |
| bottom (8) | **24** | **0** |
| most swaps | 34 | 11 |

Same longest trip. With push most items might take it, with heapify hardly any can. n × log n is a true upper limit for both, but only push really gets there.

### 4.3.5 Insertion sort

Take the next item, slide it left until the one before it isn't bigger. Like sorting cards in your hand.

```python
for i in range(1, len(s)):
    j = i
    while j > 0 and s[j] < s[j - 1]:
        s[j], s[j - 1] = s[j - 1], s[j]
        j = j - 1
```

O(n²) worst case, close to O(n) when nearly sorted. Insert into a balanced BST instead and read it in-order: O(n log n).

## 4.4 War story: airline tickets

Find the cheapest **valid** pair of flights, where you only know if a pair is valid by testing it. Building and sorting every pair was too slow.

Fix: a priority queue of pairs. Start with the cheapest. If it fails, add only the two next ones, (i+1, j) and (i, j+1). Pairs come out in price order without building them all. A hash table stops the same pair going in twice.

Lesson: if you only need the first few in order, don't sort everything.

## In Python

`heapq` has `heappush`, `heappop` and `heapify`. My version: `implementations/heap.py`.
