# ADM Chapter 2, sections 2.5 to 2.10

## 2.5 Reasoning about efficiency

The skill: find the innermost line and count how many times it runs.

1. Find the innermost line
2. Work out how many times each loop around it runs (fixed? shrinking? can it stop early?)
3. Multiply nested loops, add loops that come one after another
4. If anything can stop a loop early (`break`, a `while` with a condition, `return`), the count depends on the data. Use the worst case and write O
5. If every input takes the same number of steps, best = worst, so write Θ

### Loop patterns

| Pattern | Example | Result |
|---|---|---|
| One loop | `for i in range(n)` | Θ(n) |
| Nested, both full | `for i in range(n): for j in range(n)` | Θ(n²) |
| Nested, inner shrinks | `for i in range(n): for j in range(i)` | 0 + 1 + ... + (n−1) ≈ n²/2 = Θ(n²) |
| Can stop early | loop with `break` | O(n): best 1, worst n |
| Two separate inputs | `for i in range(n): for j in range(m)` | Θ(nm), don't merge the letters |

### O vs Θ

- Θ needs a ceiling and a floor of the same shape, so the step count has to be that shape for every input
- If the count changes with the data (best 1, worst n), you only get the O
- You can still say "the worst case is Θ(n)", because that's one specific input
- In interviews people say "O" and mean the tight bound. ADM is stricter and uses Θ when best = worst

### The four algorithms

| Algorithm | What it does | Answer | Why |
|---|---|---|---|
| Selection sort | Find the smallest item left, swap it to the front, repeat | Θ(n²) | Inner loop shrinks but never stops early. Same count on sorted and backwards lists |
| Insertion sort | Like sorting cards: slide each new item left into place | O(n²) | Best case (already sorted) ≈ n, worst case (backwards) n². Different shapes, so no Θ overall |
| Pattern matching | Does short string p (length m) appear in long string t (length n)? | O(nm) | Outer loop n − m + 1 times, inner up to m. Both can stop early (found, or mismatch). n − m + 1 ≤ n, so O(nm) |
| Matrix multiplication | Each answer cell is a row of one grid combined with a column of the other | Θ(xyz) | Three full loops over three sizes, nothing stops early |

Selection sort in Python:

```python
def selection_sort(s):
    n = len(s)
    for i in range(n):
        min_idx = i                      # assume the smallest left is at i
        for j in range(i + 1, n):        # check everything after i
            if s[j] < s[min_idx]:
                min_idx = j              # remember the new smallest
        s[i], s[min_idx] = s[min_idx], s[i]   # swap it into place
```

`min_idx` not `min`, because `min` is a built-in Python function.

Pattern matching in Python:

```python
def findmatch(p, t):
    m = len(p)
    n = len(t)
    for i in range(n - m + 1):           # every start position where p fits
        j = 0
        while j < m and t[i + j] == p[j]:   # keep going while letters match
            j += 1
        if j == m:                       # every letter matched
            return i
    return -1                            # not found
```

## 2.6 Summations

Σ is a for loop written in maths:

```
  n
  Σ  i     means    1 + 2 + 3 + ... + n
 i=1
```

| Sum | Result | Shows up in |
|---|---|---|
| 1 + 2 + ... + n | n(n + 1)/2 = Θ(n²) | Shrinking inner loops |
| Sum of iᵖ | Θ(nᵖ⁺¹) | Deeper nesting (i² sums to n³) |
| 1 + 2 + 4 + ... + 2ⁿ | Θ(2ⁿ) | Doubling |
| 1 + ½ + ¼ + ... | Θ(1), never passes 2 | Halving |

Arithmetic series (Gauss's trick): write it forwards and backwards, add in pairs. Every pair is n + 1, there are n pairs, so 2 × sum = n(n + 1).

Geometric series: the last term is bigger than all the others added together (1 + 2 + 4 = 7 < 8). So the sum is just under double the last term.
- Terms growing (a > 1): last term wins, Θ(aⁿ)
- Terms shrinking (a < 1): Θ(1)

A doubling array copies 1 + 2 + 4 + ... ≈ 2n items in total over n appends, which is why append is amortized O(1).

## 2.7 Logarithms and where they show up

log₂ n = x means 2ˣ = n. In plain words: how many times you can halve n before you hit 1.
- 1,024 items: 10 halvings (2¹⁰ = 1,024)
- About 1 million: about 20 (10 to get down to about 1,000, 10 more to get to 1)
- About 1 billion: about 30. Each extra × 1,000 only adds about 10
- Double the input: 1 extra step

| Situation | Why log shows up |
|---|---|
| Binary search (2.7.1) | Halve the list each step, so log n steps |
| Trees (2.7.2) | Height h holds up to 2ʰ leaves, so n leaves need height log₂ n (log_d n with d children per node) |
| Bits (2.7.3) | w bits store 2ʷ values, so n values need log₂ n bits. 32 bits ≈ 4 billion |
| Multiplication (2.7.4) | log(a × b) = log a + log b. Turns multiplying into adding (slide rules) |
| Fast exponentiation (2.7.5) | aⁿ = (a^(n/2))², times one extra a if n is odd. Halves n each step, so O(log n) multiplications |
| Harmonic series (2.7.6) | 1 + ½ + ⅓ + ... + 1/n ≈ ln n = Θ(log n). Comes back in quicksort |
| Criminal justice (2.7.7) | US sentences grow with the log of money stolen. Logs squash huge ranges |

## 2.8 Properties of logarithms

Bases: lg n or log₂ n (CS), ln n (base e ≈ 2.718), log₁₀ n (everyday).

| Rule | Example |
|---|---|
| log(xy) = log x + log y | log₂(8 × 4) = 3 + 2 = 5 |
| log(nᵇ) = b · log n | log₂(8²) = 2 × 3 = 6 |
| log_a b = log_c b / log_c a | log₂ n = log₁₀ n / log₁₀ 2 |

Big O takeaways:
1. The base doesn't matter. Changing base divides by a constant, which Big O drops. log₂, ln and log₁₀ of 1,000,000 are about 19.9, 13.8 and 6: different numbers, same multiple of each other. All Θ(log n)
2. The log of any polynomial is Θ(log n). log(n¹⁰⁰) = 100 log n, and the 100 gets dropped

## 2.9 War story: the Mystery of the Pyramids

Testing a number theory conjecture (every whole number is a sum of at most 5 pyramidal numbers) across a huge range of numbers. The first program was far too slow. Rethinking the algorithm made it fast enough to run: there are only about n^(1/3) pyramidal numbers below n, so precompute the sums of pairs once, then look numbers up instead of trying every combination.

The point: work out the Big O and estimate the running time before you run something. If the estimate is days or years, change the algorithm, not the hardware.

## 2.10 Advanced analysis (skim)

### 2.10.1 Unusual functions

Slowest to fastest:

1 ≪ α(n) ≪ log log n ≪ log n / log log n ≪ log n ≪ log² n ≪ √n ≪ n ≪ n log n ≪ n^(1+ε)

- α(n), inverse Ackermann: grows so slowly it's at most about 4 for any real input. Shows up in union-find
- log log n: the log of a log. Barely grows
- log n / log log n: the height of a tree where each node has log n children
- log² n: (log n)², like a log n loop inside another log n loop
- √n: bigger than any power of log, smaller than n
- n^(1+ε): n log n is smaller than n to the power of anything above 1, however tiny

### 2.10.2 Limits and dominance

f grows faster than g (f dominates g) when g(n) / f(n) heads to 0 as n gets huge.
- n² vs n³: n² / n³ = 1/n → 0, so n³ dominates
- 2ⁿ vs 3ⁿ: 2ⁿ / 3ⁿ = (2/3)ⁿ → 0, so 3ⁿ dominates 2ⁿ

Unlike logs, the base of an exponential matters. 2ⁿ and 3ⁿ are different shapes.

## What you actually need for interviews

No proofs. State the Big O of your own code and say why in a sentence:
- Shrinking inner loop: still n²
- Halving each step: log n
- Doubling array: amortized O(1)
- Loop inside a loop: multiply. One after another: add
- Best case vs worst case, and when that means O instead of Θ
