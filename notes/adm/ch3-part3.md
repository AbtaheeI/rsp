# ADM Chapter 3, sections 3.5 to 3.9

## 3.5 Priority queues

A container that always gives you the most important item next (smallest key, or largest).

- **Insert(x):** add x
- **Find-Min:** look at the smallest without removing it
- **Delete-Min:** remove the smallest

Why not just sort? New items keep arriving. Re-sorting each time is expensive, dropping one item in is cheap.

Example: on-call incidents with severity 1 to 4. They arrive in any order, you always take the lowest number next.

| | Unsorted array | Sorted array | Balanced BST |
|---|---|---|---|
| Insert | O(1) | O(n) | O(log n) |
| Find-Min | O(1) | O(1) | O(1) |
| Delete-Min | O(n) | O(1) | O(log n) |

- **Find-Min is O(1) everywhere:** keep a variable pointing at the min. Insert compares against it. Delete-Min has to find the new min, but that cost counts as part of the delete
- **Sorted array Delete-Min is O(1):** store it largest first, so the min is at the end and nothing shifts

The heap is the best way to build one (4.3).

## 3.6 War story: stripping triangulations

Only skimmed. Using a priority queue as the right data structure made a slow program fast.

## 3.7 Hashing

Reading `array[i]` is O(1) if you know i. A hash function turns any key into an i.

**Step 1: string to a big number.** Treat letters as digits in base α (alphabet size, 26 for lowercase). a = 0, b = 1, c = 2.

```
"cab":  26³ + 26²×2 + 26¹×0 + 26⁰×1 = 17576 + 1352 + 0 + 1 = 18929
```

The extra 26³ at the front stops strings of different lengths matching ("a" and "aa" would both be 0).

**Step 2: shrink it to fit.** `H mod m`, where m is the number of slots. With m = 11: 18929 mod 11 = 9, so slot 9.

m should be a large prime, not close to 2ⁱ − 1. With m = 10, the keys 10, 20, 30, 40, 50 all land in slot 0. With m = 11 they spread out.

### 3.7.1 Collisions

Two different keys in the same slot. Always happens eventually, because there are far more keys than slots.

Both examples: m = 5, `H(x) = x mod 5`, insert 3, 7, 13, 4.

**Chaining:** each slot is a linked list (a bucket). New items go at the head.

```
slot 2:  7
slot 3:  13 -> 3
slot 4:  4
```

Costs extra memory for pointers.

**Open addressing:** plain array, one item per slot. If it's taken, try the next one, wrapping at the end (sequential probing).

```
index:  0   1   2   3   4
value:  4   -   7   3   13
```

- Search: start at the hash slot, keep stepping, stop at an empty cell
- Delete is ugly: remove 13 and slot 4 is empty, so searching for 4 stops there and misses it in slot 0. Fix: reinsert everything in the rest of the run
- Can't hold more than m items, and gets slow when nearly full

The table stores the key too, because the slot only tells you where to start looking.

Costs with chaining (doubly linked lists):

| | Expected | Worst |
|---|---|---|
| Search | O(n/m) | O(n) |
| Insert | O(1) | O(1) |
| Delete | O(1) | O(1) |
| Min, max, pred, succ | O(n + m) | O(n + m) |

- **Search worst case:** everything in one bucket
- **Delete O(1):** you're given the node, and doubly linked means no walk to find the previous one
- **Min, max, pred, succ:** hashing keeps no order, so check every bucket. Need order? Use a BST or heap

**Resizing (not in this section of the book):** n/m is the load factor. When it gets too high, make a bigger table and **rehash** every item, because the slot depends on m. One resize is O(n), but O(1) amortized per insert, same as the dynamic array doubling.

Say "O(1) average, O(n) worst case" in interviews.

Real ones: Python `dict`, Rust and Go use open addressing. Java `HashMap` and C++ `unordered_map` use chaining.

### 3.7.2 Duplicate detection

Turn a big object into one number and compare the numbers.

- **Is this page a duplicate?** Different hash means definitely different. Same hash means maybe, so compare the full text of just those
- **Is part of it plagiarised?** One changed letter changes the whole hash, so hash every overlapping window of w characters instead. Downside: as many hashes as characters
- **Prove a file didn't change:** hand over the hash first and the file later. For a sealed bid, add a random string before hashing, or someone can guess amounts until one matches. Same idea as `sha256sum` on a download

### 3.7.3 Other tricks

Hashing is many-to-one: several inputs can share an output. Useful as long as not too many do.

### 3.7.4 Canonicalization

Turn different versions of the same thing into one standard form.

```
kale, lake, leak  →  "aekl"
```

Sort each word's letters and use that as the key. Building the table goes through all n words once. After that, a query is one lookup plus the matches, instead of checking all n words every time.

Here you **want** collisions, because they group things.

### 3.7.5 Compaction (fingerprinting)

Work with a small stand-in instead of the big object. To sort books by their text, sort by the first 100 characters and only compare full texts on a tie.

A prefix keeps the order. A normal hash doesn't, so it can't be used for sorting.

## 3.8 Specialised data structures

Just know they exist:

- **Strings:** suffix trees and suffix arrays
- **Geometry:** polygon as an array of points, kd-trees for searching by location
- **Graphs:** adjacency matrix or adjacency list (ch7)
- **Sets:** dictionary, or a bit vector (bit i is 1 if i is in the set)

## 3.9 War story: String 'em Up

DNA sequencing. About n² joined strings, each needing k − 1 dictionary lookups. Profiling showed nearly all the time went on lookups, so they kept swapping the dictionary:

| Dictionary | Result | Time at length 2,048 |
|---|---|---|
| Binary search tree | O(k log n) per lookup | 11,442 s |
| Hash table | O(k) per lookup | 942 s |
| Suffix tree | Faster, ran out of memory at 4,096 | 554 s |
| Compressed suffix tree | Linear space, got to 65,536 | 39 s |

Suffix trees win because each lookup overlaps the last one (`BCDE`, then `CDEF`). A hash table rereads all k characters, a suffix tree checks one new one.

Lessons:
1. Profile to find the slow operation
2. Pick a structure that makes that operation fast
3. Still slow? Look for a pattern in the queries
