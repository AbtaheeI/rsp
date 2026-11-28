# ADM Chapter 2, sections 2.1 to 2.4

## The one idea

Big O asks: when the input gets bigger, how fast does the work grow?
Not the exact step count, just the shape of the growth.

- n: double the input, the work doubles
- n²: double the input, the work goes up 4 times
- n³: double the input, the work goes up 8 times

## 2.1 The RAM model

How ADM counts cost:

- Each simple operation (+, *, =, if, a function call) is 1 step
- Each memory access is 1 step
- Loops and function calls are not 1 step. They cost whatever is inside them, times how many times they run

Best, worst and average case are three different questions about the same algorithm:

- Best case: the input that makes it finish fastest
- Worst case: the input that makes it slowest (the one we usually care about)
- Average case: the expected cost over all inputs

## 2.2 O, Ω and Θ

Think of them as ≤, ≥ and =, but for growth.

| Notation | Plain words | Like |
|---|---|---|
| f(n) = O(g(n)) | f grows no faster than g | ≤ |
| f(n) = Ω(g(n)) | f grows no slower than g | ≥ |
| f(n) = Θ(g(n)) | f grows the same as g | = |

Formal definitions:

- O: there is some c and n₀ where f(n) ≤ c · g(n) for every n ≥ n₀ (a ceiling)
- Ω: there is some c and n₀ where f(n) ≥ c · g(n) for every n ≥ n₀ (a floor)
- Θ: there are c₁, c₂ and n₀ where c₂ · g(n) ≤ f(n) ≤ c₁ · g(n) for every n ≥ n₀ (trapped between both)

What the pieces mean:

- c means "ignore the number in front". 3n² and n² are the same shape
- n₀ means "ignore small inputs". Only what happens past n₀ counts
- "There exists" means you only need to find one c and one n₀ that work

To prove something IS O or Ω: find one c and n₀ that work.
To prove something is NOT O or Ω: show that every c fails.

### Worked example: 3n² + 10n = Θ(n²)

Ceiling (O):
- c = 4, n₀ = 10
- Gap: 4n² - (3n² + 10n) = n² - 10n
- n² = n × n and 10n = 10 × n, so n² ≥ 10n exactly when n ≥ 10
- So the gap is never negative from n = 10 on

c = 3 does not work as a ceiling: 3n² is always missing the 10n, and 10n grows, so 3n² never catches up.

Floor (Ω):
- c = 2, n₀ = 1
- Gap: (3n² + 10n) - 2n² = n² + 10n
- Both parts are positive for n ≥ 1, so the gap is positive

Θ:
- Only one n₀ is allowed for both, so use the bigger one: n₀ = 10
- The floor already holds for every n ≥ 1, and every n ≥ 10 is also ≥ 1, so starting at 10 loses nothing
- Using the average of the two n₀ values does not work: at n = 6, 3n² + 10n = 168 but 4n² = 144

n is input size, so it is never negative. Don't test negative values.

### Loose bounds are still true

3n² + 10n = O(n³) is true, the same way 5 ≤ 10 is true. It is correct, just not tight.
"=" here really means "is one of". O(n³) is a group of functions, and n² is in it. It only reads one way.

Book error (3rd ed): the reason printed for 3n² - 100n + 6 = Ω(n) is wrong. It shows f(n) < cn³, which is about n³ and proves no floor. The claim is still true.

## 2.3 Growth rates and dominance

Slowest to fastest:

1 ≪ log n ≪ n ≪ n log n ≪ n² ≪ n³ ≪ 2ⁿ ≪ n!

Why 2ⁿ beats n³ even though n³ starts ahead (n³ is bigger at n = 5):

- Add 1 to n and 2ⁿ always doubles: 2ⁿ⁺¹ = 2 × 2ⁿ
- Add 1 to n and n³ grows by less and less: 10 to 11 is 1.33 times, 100 to 101 is 1.03 times
- n³'s growth factor keeps shrinking towards 1, while 2ⁿ's stays at 2, so 2ⁿ overtakes and stays ahead

Notation: 2ⁿ is 2 to the power of n. 2n is 2 times n, a straight line. Same with n² vs n*2.

## 2.4 Working with Big O

### Adding: do this, then do that

The bigger one wins, the smaller one disappears.
- n² + n = Θ(n²)
- Loop n times, then one binary search after: n + log n = Θ(n)

### Multiplying: do this for each time you do that

Both stay, as long as both are growing.

```python
for i in range(n):        # runs n times
    for j in range(m):    # runs m times for EACH i
        print(i, j)       # 1 step
```

Total: n × m.

- Loop n times, binary search (log n) inside each one: n × log n = Θ(n log n)
- A constant still drops: 5 × n = Θ(n), because 5 doesn't grow
- n! log n is a genuinely bigger shape than n!, because log n keeps growing

The rule works the same for all three:
- O(f) · O(g) = O(f · g)
- Ω(f) · Ω(g) = Ω(f · g)
- Θ(f) · Θ(g) = Θ(f · g)

## The shortcut you'll actually use

Keep the biggest term, drop the number in front. That gives Θ.
Example: 5n³ + 2n² + 1000 = Θ(n³). It is O(n⁴) (n⁴ sits above it) but not Ω(n⁴) (n³ grows slower than n⁴).
The c and n₀ proofs are there to show why this shortcut is allowed.
