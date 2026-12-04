# ADM Chapter 3, sections 3.3 to 3.4

## 3.3 Dictionaries

"Dictionary" here doesn't mean Python's `dict`. It means a list of operations. Any structure that can do these seven things is a dictionary:

- **Search(k):** is k in there?
- **Insert(x):** add x
- **Delete(x):** remove x. The book assumes you're given where x is, so no search first
- **Min / Max:** smallest / biggest item
- **Predecessor(x):** next smaller item in sorted order
- **Successor(x):** next bigger item in sorted order

Predecessor and successor are about value order, not position. In 3, 7, 1, 9: successor of 3 is 7, predecessor of 3 is 1.

Same idea as the stack: a stack is push, pop, peek, built on a list or on nodes. A dictionary is these seven, built on arrays, linked lists or trees. Same jobs, different storage, different costs.

### Arrays

| Operation | Unsorted | Sorted |
|---|---|---|
| Search | O(n) | O(log n) |
| Insert | O(1) | O(n) |
| Delete | O(1)* | O(n) |
| Successor | O(n) | O(1) |
| Predecessor | O(n) | O(1) |
| Min | O(n) | O(1) |
| Max | O(n) | O(1) |

Unsorted, e.g. `[7, 1, 9, 3]`:
- Search: nothing tells you where k is, so check everything. Worst case: k is missing
- Insert: put it in the next empty slot at the end
- Delete*: copy the **last item into the gap** and shrink n. Order doesn't matter, so that's allowed. Shifting everything left would be O(n)
- Pred / succ / min / max: the neighbour in the array isn't the neighbour in value, so check everything
- Why not keep a min variable? Reading it would be O(1), but deleting the min means rescanning for a new one, which breaks O(1) delete

Sorted, e.g. `[1, 3, 7, 9]`:
- Search: binary search, about log₂ n halvings
- Min / max: first and last slots
- Pred / succ: one slot either side
- Insert / delete: everything after the spot shifts. The swap-with-last trick would break the order

| | Unsorted | Sorted |
|---|---|---|
| Good at | Insert, delete | Search, min, max, pred, succ |
| Bad at | Anything that needs order | Insert, delete |

### Linked lists

Doubly linked: each node also points back to the previous node.

```
singly:  [1] → [3] → [7]
doubly:  [1] ⇄ [3] ⇄ [7]
```

| Operation | Singly unsorted | Singly sorted | Doubly unsorted | Doubly sorted |
|---|---|---|---|---|
| Search | O(n) | O(n) | O(n) | O(n) |
| Insert | O(1) | O(n) | O(1) | O(n) |
| Delete | O(n)* | O(n)* | O(1) | O(1) |
| Successor | O(n) | O(1) | O(n) | O(1) |
| Predecessor | O(n) | O(n)* | O(n) | O(1) |
| Min | O(1)* | O(1) | O(n) | O(1) |
| Max | O(1)* | O(1)* | O(n) | O(1) |

- **Search is O(n) everywhere:** binary search needs to jump to the middle, and a list has to walk there. Sorting only lets you stop early (looking for Abbott and you've reached Costello? Not there)
- **Insert:** unsorted goes at the front, O(1). Sorted has to walk to the right spot, O(n)
- **Delete:** singly needs the node before x, which means walking, O(n). Doubly has `x.prev`, O(1)
- **Successor, sorted:** just `x.next`, O(1)
- **Predecessor, sorted:** singly has to walk to find the node before x. Doubly uses `x.prev`
- **Min, sorted:** the head. **Max, sorted:** keep a tail pointer. In doubly, a deleted tail is replaced by `tail.prev`

The asterisks:
- **Singly sorted max O(1)\*:** deleting the tail means walking to find the new one. But singly delete is already O(n), so one more walk costs nothing extra
- **Singly unsorted min / max O(1)\*:** keep min and max variables. Insert compares, O(1). Delete is already O(n), so it can afford to rescan
- **Doubly unsorted min / max O(n):** doubly delete is O(1), so it can't afford a rescan. Being fast at delete costs you here

Footnote trick: delete x from a singly list without its predecessor by copying the next node's value into x, then unlinking the next node. Breaks when x is the last node.

## 3.4 Binary search trees

Nothing so far is fast at both search and updates. A BST tries to be.

The idea: binary search needs to jump to the middle, then the middle of a half. Give each node **two** pointers, one to the middle of the smaller half and one to the middle of the bigger half. That's a tree.

It's the guess-the-number game. Guess 4 for 1 to 7, then 2 or 6, then the answer. Every path of that game:

```
            4
          /   \
        2       6
       / \     / \
      1   3   5   7
```

- A rooted binary tree is either empty, or a root node with a left subtree and a right subtree, which are trees themselves (a recursive object again)
- **The BST rule:** for every node, everything in its left subtree is smaller and everything in its right subtree is bigger. The whole subtree, not just the children
- Given a shape and a set of keys, only one placement follows the rule. So the **shape** decides everything, and the shape comes from the insert order

Footnote: avoid duplicate keys, they cause subtle bugs. If you need them, give each node a list of items with that key.

### 3.4.1 Implementing BSTs

Each node: **item** (the data), **left**, **right**, and an optional **parent** (like the back pointer in a doubly linked list).

**Search, O(h):** at each node, found it? Smaller → search left. Bigger → search right. NULL → not there. Works because each subtree is a BST too.
- Find 5: 4 → right → 6 → left → 5
- Find 8: 4 → 6 → 7 → right is NULL → not there

h is the **height**, the number of levels. Each step goes down one level.

**Min / max, O(h):** min is as far left as you can go (4 → 2 → 1). Max is as far right (4 → 6 → 7). No need to compare values.

Loop condition matters:
- `while current is not None` ends on `None`: you walked past the last node. Fine for visiting everything (search, len)
- `while current.left is not None` stops **on** the last node, so you can use it (min, max, linked list delete checking `current.next`). Check for an empty tree first, or `root.left` crashes

**In-order traversal, O(n):** left side, then me, then right side. In a BST that prints everything sorted: sorting for free.

Trace on 2 with children 1 and 3: go left to 1 → 1's left is NULL → print 1 → 1's right is NULL → back to 2 → print 2 → go right to 3 → print 3. Output 1 2 3.

| Order | Steps | 1 to 7 tree | 3-node tree |
|---|---|---|---|
| In-order | left, me, right | 1 2 3 4 5 6 7 | 1 2 3 |
| Pre-order | me, left, right | 4 2 1 3 6 5 7 | 2 1 3 |
| Post-order | left, right, me | 1 3 2 5 7 6 4 | 1 3 2 |

Pre / post aren't useful for BSTs. Post-order fits maths trees: in (2 + 3) × 4, every operator needs its children worked out first, so post-order gives 2, 3, +, 4, ×.

**Insert, O(h):** search for x. The search ends at an empty spot, and that's the only place x can go. Hang it there.
- Insert 5 into 4 (2, 6): 4 → right → 6 → left is empty → put 5 there
- C passes `**l` (the arrow to change) and the parent pointer. In Python: at each node, if the child on your side is `None`, set it to the new node, otherwise move into it

**Delete, O(h), three cases:**

1. **Leaf (no children):** cut it off. Its parent's arrow becomes `None`
2. **One child:** connect its parent straight to its child, like skipping a node in a linked list. Everything under it already fits on that side
3. **Two children:** find its **successor**, the smallest value in its right subtree (go right once, then left as far as possible). Copy the successor's value into the node, then delete the original successor, which has no left child, so it's always case 1 or 2. It works because the successor is bigger than everything on the left and smaller than everything else on the right. The predecessor (biggest on the left) works too

### 3.4.2 How good are BSTs?

- All operations are O(h). Best case h ≈ log n (perfectly balanced: 7 nodes, 3 levels)
- The shape comes from the insert order. Insert sorted (1, 2, 3, 4) and you get a **chain**: every node goes right, height n, basically a linked list, O(n) search
- Heights range from log n to n
- Average: if every one of the n! insert orders is equally likely (3 items have 3! = 6 orders), the height is Θ(log n) with high probability. The bad orders like sorted are rare
- **Randomisation:** shuffle before inserting and a bushy tree is very likely. Quicksort uses the same idea later

Building the tree costs something too:
- From a sorted array: O(n) (middle as root, repeat on each half)
- n inserts into a bushy tree: O(n log n)
- n inserts in sorted order: O(n²)
- Build once, then search and insert many times

Average case is not amortized:
- **Amortized:** a guarantee for any sequence (dynamic array append). No luck
- **Average case:** depends on the input being random. A sorted input makes every search on a plain BST O(n), every time, and nothing pays it back

### 3.4.3 Balanced search trees

- A balanced tree adjusts itself a little after each insert and delete, so the height is **always** O(log n), whatever the insert order
- So insert, delete and search are all guaranteed O(log n)
- Examples: red-black trees, splay trees (details in ADM 15.1)
- You don't need to build one. Know they exist, and treat them as a black box: when analysing an algorithm, assume dictionary operations cost O(log n)

Take-home lesson: picking the wrong data structure can be a disaster. Picking the very best one matters less, because several usually perform about the same.

In Python there's no balanced BST built in. `dict` and `set` are hash tables (later in the chapter), and `bisect` on a sorted list covers some of the same jobs.
