# Weekly updates

## Week 6 (finished Sun 13 Dec 2026)

Plan week 6 is dated 23 to 29 Nov, so I'm about two weeks behind the plan's dates. Nutanix has started.

### Done

**RSP**
- ADM 2.1 to 2.4: O, Ω and Θ with c and n₀, dominance, adding vs multiplying
- ADM 2.5 to end: reasoning about loops (selection sort, insertion sort, pattern matching, matrix multiplication), summations, logs, the war story, a skim of advanced analysis
- ADM 3.1 to 3.2: arrays vs linked lists, dynamic arrays and amortized cost, pointers, stacks and queues
- ADM 3.3 to 3.4: dictionaries (array and linked list cost tables), BSTs, balanced trees
- Implementations: `dynamic_array.py` (with tests, copy counter 1023 for 1000 appends), `linked_list_basic.py`, `stack.py` (array and linked), `queue.py` (linked, with a tail pointer), `sorted_array_dict.py`, `bst_basic.py`
- Sunday recap: explained ch1 to 2 cold, then retried what broke. Redid 5 CTCI Big O misses
- Notes: `adm/ch2-part1.md`, `adm/ch2-part2.md`, `adm/ch3-part1.md`, `adm/ch3-part2.md`

**SRE**
- Networking 1: OSI and TCP/IP, TCP vs UDP, the handshake, ports and sockets. Lab with `ss` and `nc` over TCP and UDP
- DNS and HTTP: how lookups work, record types, TTL, HTTP methods, status codes and headers, TLS. Lab with `dig`, `dig +trace` and `curl -v`. Tracked down `dig +trace` timing out: the VM has no working IPv6, fixed with `-4`
- Notes in SRE-Prep: `networking/01-tcp-ip.md`, `networking/02-dns-http.md`

### Not done
- Tests for the implementations other than `dynamic_array.py` (chose to skip)
- The LeetCode problems added to Wednesday (only doing them when I ask)

### What was hard
- Formal Big O proofs. Picking c and n₀ is fine now, but I still have to work through why the gap stays positive
- Summations: I know where each one shows up, but I mix up what the doubling sum adds up to (Θ of the last term) with amortized O(1) per append
- Amortized vs average case. Amortized is a guarantee for any input, average only holds if the input is random
- Two-input Big O: adding vs multiplying when one step happens once and the other runs in a loop
- BST insert: needed `while True` with the check on the side x is going to, standing on the parent. Took a lot of attempts
- Binary search insert: why `left` ends up on the right spot, and why the loop needs `<=`
- Recursion in traversals (pre, in and post-order)
- The DNS hierarchy, until the office building comparison clicked

### Next week
- ADM 3.5 to end, then ch4 (sorting): linked list, BST, heap, mergesort and quicksort implementations
- SRE: IP addressing and subnets, TLS and load balancers, packet capture, Linux troubleshooting
