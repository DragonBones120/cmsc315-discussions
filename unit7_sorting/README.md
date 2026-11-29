# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Implementation

### Scenario

I kept the Palworld theme from Units 3–6. Dataset #1 was the Paldeck numbers of the same 12 Pals, in the order my server caught them. Dataset #2 was the levels of the Pals working at my base, which included duplicate values. The real-world example sorted my Pal box by level for a "strongest Pals" screen. Pals that shared a level had to stay in the order they were caught, which was the same stability requirement a streaming service has when titles share a rating.

### How to Run

From the repository root:

```
python unit7_sorting/unit7_discussion.py
```

### Design

| Function | What it did |
|---|---|
| `bubble_sort` | Copied the list, then made passes comparing neighbors and swapping when the left value was larger. The inner loop shrank by one each pass (the largest value was already in place at the end), and a `swapped` flag stopped the sort early after a pass with no swaps. |
| `merge_sort` | Returned a copy for 0 or 1 items (base case), otherwise split at the middle, sorted each half recursively, and merged them. |
| `merge` | Compared the fronts of the two sorted halves, appended the smaller value, and then appended whatever was left in the other half. |

- **Stability:** bubble sort swapped only on `>` and merge took from the left half on `<=`, so equal values never changed their relative order. Both sorts were stable.
- **My additions:** both sorts took an optional `key` function (like `sorted()`) so they could sort Pal records by level, and an optional `counter` dict that counted comparisons. I compared the algorithms by comparison counts because they were exact and the same on every run, while timings varied. `run_both()` printed each dataset with both results and checked them against Python's `sorted()`.

### Results

| Dataset | Bubble sort comparisons | Merge sort comparisons |
|---|---|---|
| #1: 12 Paldeck numbers | 60 | 33 |
| #2: 10 levels with duplicates | 45 | 24 |

Both algorithms produced the same list as `sorted()` for every dataset.

### Edge Cases Tested

| Test | Result |
|---|---|
| Empty list | Both returned `[]` with 0 comparisons. Bubble sort's outer loop was `range(-1)` and never ran, and merge sort hit its base case. |
| Single element | Both returned `[42]` with 0 comparisons. |
| Already sorted | Bubble sort made one pass (7 comparisons) and stopped early. Merge sort still made 12. This was bubble sort's best case. |
| Reverse sorted | Bubble sort swapped on every comparison: n(n−1)/2 = 28. Merge sort needed 12. This was bubble sort's worst case. |
| All duplicates | `[7, 7, 7, 7, 7]` came back unchanged. Bubble sort never swapped equal values and stopped after one pass. |
| Original not modified | `[3, 1, 2]` was unchanged after both sorts, because both copied the list first. |
| Mixed types | `[3, "Lamball", 1]` raised `TypeError` in both sorts, because Python 3 cannot compare `int` and `str`. Failing fast was better than returning a wrongly ordered list. |

### Performance (random data, fixed seed)

| n | Bubble comparisons | Bubble time | Merge comparisons | Merge time |
|---|---|---|---|---|
| 250 | 30,989 | 2.93 ms | 1,679 | 0.27 ms |
| 500 | 124,714 | 12.16 ms | 3,869 | 0.60 ms |
| 1,000 | 499,472 | 52.53 ms | 8,740 | 1.31 ms |
| 2,000 | 1,998,847 | 213.90 ms | 19,484 | 3.06 ms |

Times were from one run and varied a little. Each time n doubled, bubble sort's work grew about 4x (O(n²)), while merge sort's grew about 2.2x (O(n log n)). At n = 2,000, bubble sort made about 100 times as many comparisons.

Starting order mattered for bubble sort (n = 2,000):

| Starting order | Bubble comparisons | Merge comparisons |
|---|---|---|
| Already sorted | 1,999 | 10,864 |
| Nearly sorted (one adjacent swap) | 3,997 | 10,865 |
| Reverse sorted | 1,999,000 | 11,088 |

### Observations

- Merge sort scaled better because it halved the problem about log₂ n times and did O(n) merging per level. Bubble sort could only move a value one position per swap, so it needed up to n passes of up to n comparisons.
- Bubble sort's early exit made it faster than merge sort on data that was already sorted or nearly sorted. That was its one real advantage.
- Merge sort's cost was extra memory: it built new lists at every level (O(n) extra space), while bubble sort sorted the copy in place.
- Both sorts were stable, which the real-world example showed: Lamball stayed before Cattiva (both level 8) and Chillet stayed before Mossanda (both level 23).
- Merge sort's two halves were independent, so they could be sorted on different machines and merged afterward. That made it a good fit for distributed systems. Bubble sort's passes depended on each other and could not be split up that way.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.