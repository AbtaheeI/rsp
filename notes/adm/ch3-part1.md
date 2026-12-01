# ADM Chapter 3, sections 3.1 to 3.2

## Memory first

Memory (RAM) is a long row of numbered boxes. Each box has an address and holds a value.
RAM is where a running program keeps its data. It's not storage (your SSD), it's much smaller, and it's wiped when the program ends.

Every data structure stores items in one of two ways:

| | Contiguous | Linked |
|---|---|---|
| How | One unbroken block, items side by side | Scattered chunks, each holding the address of the next |
| Like | Friends in cinema seats 10, 11, 12, 13 | A treasure hunt, each clue says where the next one is |
| Examples | Arrays, matrices, heaps, hash tables | Linked lists, trees, graph adjacency lists |

## 3.1.1 Arrays

Advantages:
- **O(1) access:** every slot is the same size, so item i is at start + (i × slot size). No searching needed
- **Space efficient:** only the values are stored. No pointers, no end-of-record markers
- **Memory locality:** the CPU cache is small, fast memory (RAM is roughly 100 times slower). Reading one box pulls the boxes around it into the cache too. Array neighbours come along for free, so looping through an array mostly hits the cache. Both loops are O(n), but arrays are faster in practice. Big O doesn't show this

Downside: a static array can't grow. Make room for n items and item n + 1 has nowhere to go.

### Dynamic arrays

An array that grows by itself. "Dynamic" means its size can change while the program runs. A Python list is one (so is Java's ArrayList).

When full:
1. Get a new block twice the size
2. Copy everything into the first half
3. Give the old block back

Cost of copying, inserting 8 items starting from size 1:

| Insert | What happens | Copies |
|---|---|---|
| 1 | goes in | 0 |
| 2 | grow 1 → 2 | 1 |
| 3 | grow 2 → 4 | 2 |
| 4 | goes in | 0 |
| 5 | grow 4 → 8 | 4 |
| 6, 7, 8 | go in | 0 |

Total with the book's final doubling: 1 + 2 + 4 + 8 = 15.
Flip it: 8 + 4 + 2 + 1 = 8 × (1 + ½ + ¼ + ⅛). The bracket never reaches 2 (walk half the remaining distance to a wall each step and you never hit it). So total < 2n.

| n | Total copies | Copies per item |
|---|---|---|
| 8 | 15 | ≈ 1.9 |
| 1,024 | 2,047 | ≈ 2 |
| 1,000,000 | ≈ 2,000,000 | ≈ 2 |

Copies per item stay around 2 whatever n is. A cost that doesn't grow with n is O(1).

| Operation | Big O |
|---|---|
| Append, on average | Amortized O(1) |
| Append, the single one that triggers a doubling | O(n) |
| Insert in the middle (`list.insert(i, x)`) | O(n) every time, everything after i shifts right |

Amortized:
- You lose the promise that every single append is fast
- You get the promise that the total after n appends is O(n), for any sequence. Not luck, guaranteed
- Like a bank account: rent day is expensive, but yearly spending stays under control
- It has to be doubling. Growing by a fixed amount (say +10 slots) means copies far more often, around n² total, so amortized O(n)
- Matters when one slow moment is unacceptable (a game frame). Fine for most code

## 3.1.2 Pointers and linked structures

A pointer holds an address, not the thing itself. Like a phone number: the person can move and you can still reach them, and many people can have the same number.

C syntax, just to read the book:
- `p`: a pointer, holds an address
- `*p`: follow the pointer, get what's there
- `&x`: the address of x
- `NULL` (or NIL): points nowhere. Marks the end of a list or an unset pointer
- `p->item`: follow p, then read the `item` field. In Python it's `p.item`
- `malloc(sizeof(list))`: ask for enough memory for one node. Python does this whenever you make an object
- `free(x)`: give memory back. Python's garbage collector does this for you once nothing points to an object

A **node** is one box in the chain: the data plus a pointer to the next node.

```
head → [Turing | →] → [Knuth | →] → [Karp | NIL]
```

The **head** is a pointer to the first node. It's how you find the list at all.

```c
typedef struct list {
    item_type item;        // the data
    struct list *next;     // pointer to the next node of the same kind
} list;
```

In Python every variable is already a pointer (`a = b` with an object doesn't copy), so no `*` or `&`. `NULL` is `None`. A node is an object with the data and `next` (another node or `None`).

### Search: O(n)

Recursive idea: check this node. If it's not there, search the rest of the list. If you run off the end (NULL), it isn't there.

Trace for Karp in Turing → Knuth → Karp: Turing no → Knuth no → Karp found, passed back up through each call.

Python stops recursion at about 1,000 calls deep, so a long list would crash a recursive search. A `while` loop moving along `next` does the same job safely.

### Insert at the front: O(1)

1. Make a new node holding x
2. Point its `next` at the current head
3. Move the head to the new node

```
head → Turing → Knuth
head → Hopper → Turing → Knuth
```

Order matters: move the head first and nothing points to Turing anymore, so you lose the rest of the list.

- Insert at the front is fast because the head already tells you where the front is
- Insert at the end means walking the whole list to find the last node: O(n). Unless you keep a **tail** pointer, then O(1)
- Inserting A, B, C at the front gives C → B → A. The order comes out reversed. That's exactly a stack

Why C uses `**l` (a pointer to a pointer): a C function gets a copy of what you pass in, so to change the real head variable outside the function you pass its address. In Python the list class keeps `self.head` and a method changes it directly.

### Delete: O(n)

You need the **predecessor** (the node before x), because its `next` points at x and has to change.

`item_ahead` returns NULL in two cases:
- x isn't in the list
- x **is** the head (nothing points to the head)

Then:
- No predecessor → x is the head → move the head to the second node
- Otherwise → `pred.next = x.next`, so the predecessor skips over x

```
A → [x] → C
A ───────→ C
```

- Finding the predecessor walks the list, so O(n). The unlink itself is O(1)
- Bug in the book's version: it assumes x is in the list. If it isn't, pred is NULL and it deletes the head by mistake
- Dangling reference: after `free`, x still holds the old address, but that memory isn't yours. Using it can crash

## 3.1.3 Comparison

| | Array | Linked list |
|---|---|---|
| Access item i | O(1) | O(n) |
| Search | O(n) (O(log n) if sorted, binary search) | O(n) |
| Insert at front | O(n), shift everything | O(1) |
| Insert at end | Amortized O(1) (dynamic) | O(n), or O(1) with a tail pointer |
| Insert / delete in the middle | O(n), shifting | O(1) to relink once you're there, O(n) to get there |
| Extra memory | None | One pointer per node (8 bytes) |
| Cache | Great | Poor, jumping around memory |
| Overflow | Static array is full at the size you picked | Only when the whole of RAM runs out |

Linked advantages:
- Never overflows unless RAM is actually used up. Each node asks for its own small chunk anywhere free
- Insert and delete just change arrows instead of shifting items
- Big records: moving 8-byte pointers beats copying 1 KB records

Array advantages: no pointer overhead, O(1) access, cache-friendly.

Take-home lesson: grabbing memory as you need it gives flexibility.

### Recursive objects

If you take a piece off and what's left is the same kind of thing, only smaller, it's recursive.

```
A → B → C → D
    B → C → D
        C → D
            D
          (empty)
```

- A list is a first node plus a smaller list
- An array splits into two smaller arrays

So solve a problem by handling one piece yourself, then asking the same question on what's left:
- Sum of a list = first number + sum of the rest. Sum of an empty list = 0
- 3 → 5 → 2: 3 + (5 + (2 + 0)) = 10
- Binary search and quicksort split an array and repeat on the parts

## 3.2 Stacks and queues

| | Stack | Queue |
|---|---|---|
| Order | LIFO: last in, first out | FIFO: first in, first out |
| Put / get | push / pop | enqueue / dequeue |
| Real world | People crammed in a train carriage, food in a fridge | A line at a counter |
| Where it shows up | Recursion (the call stack), when order doesn't matter | Simulations, anything where order matters |

- A stack is simple and fast, so it's the default when order doesn't matter, like batch jobs (a pile of tasks nobody is waiting on individually: resizing 1,000 photos overnight, processing yesterday's logs)
- A queue is the fairest for people: FIFO minimises the **maximum** wait. The **average** wait is the same either way
- Data has "infinite patience": a number waiting doesn't get annoyed, so fairness is moot. Pick a queue only when order matters for the result
- Queues are slightly trickier to build than stacks

In Python:
- Stack: a list with `append()` and `pop()`, both at the end, so O(1)
- Queue: `collections.deque` with `append()` and `popleft()`, both O(1). Not a list with `pop(0)`, which shifts everything left, O(n)
