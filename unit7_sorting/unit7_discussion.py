"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import random
import time


# ---------------------------------------------------------------------
# Student-added helpers
# ---------------------------------------------------------------------
# Both sorts take two optional arguments that the starter did not have:
#   key     - a function that picks the value to compare (like the key=
#             argument of Python's sorted()). The default compares the
#             items themselves. The real-world example uses it to sort Pal
#             records by level.
#   counter - a dict with a "comparisons" entry. Every time two values
#             are compared, the sort adds 1. Counting comparisons gives the
#             same numbers on every run, unlike timings, so it is a fair
#             way to compare the two algorithms.
# Calling bubble_sort(lst) or merge_sort(lst) with no extras still works
# exactly as the starter described.

def identity(value):
    """Default key: compare the items themselves."""
    return value


def count(counter):
    """Add one comparison to the counter, if one was passed in."""
    if counter is not None:
        counter["comparisons"] = counter.get("comparisons", 0) + 1


def bubble_sort(lst, key=identity, counter=None):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Work on a copy so the caller's list is never changed. The edge case
    # section checks this.
    result = list(lst)
    n = len(result)

    # Each pass walks the unsorted part and "bubbles" the largest value in
    # it to the end. After pass i, the last i + 1 slots are final, so the
    # inner loop stops at n - 1 - i and never re-checks the sorted tail.
    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            count(counter)
            # Compare neighbors. Using > (not >=) means equal values are
            # never swapped, so items with the same key keep their
            # original order. That makes bubble sort stable.
            if key(result[j]) > key(result[j + 1]):
                # Python swaps with tuple assignment, no temp variable needed.
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # Early exit: a full pass with no swaps means every neighbor pair
        # is in order, so the list is sorted. This makes an already sorted
        # list cost one O(n) pass instead of O(n^2).
        if not swapped:
            break

    return result


def merge_sort(lst, key=identity, counter=None):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list of 0 or 1 items is already sorted. Return a copy
    # so the result is always a new list, like bubble_sort.
    if len(lst) <= 1:
        return list(lst)

    # Divide: split at the middle. Each level of recursion halves the
    # list, so there are about log2(n) levels.
    mid = len(lst) // 2

    # Conquer: sort each half with the same function (recursion).
    left = merge_sort(lst[:mid], key, counter)
    right = merge_sort(lst[mid:], key, counter)

    # Combine: merge the two sorted halves. Each level of recursion does
    # O(n) total merging work, and there are log n levels: O(n log n).
    return merge(left, right, key, counter)


def merge(left, right, key=identity, counter=None):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = j = 0  # next unused position in left and in right

    # Both lists are already sorted, so the smallest remaining value is
    # always at the front of one of them. Compare the two fronts and take
    # the smaller one. Every comparison places one value, so merging is
    # linear in the total length.
    while i < len(left) and j < len(right):
        count(counter)
        # <= (not <) takes from the LEFT list on a tie. Left items came
        # first in the original list, so equal keys keep their original
        # order. That makes merge sort stable.
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # One list ran out. Everything left in the other is already sorted and
    # larger than what was placed, so append it without more comparisons.
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def run_both(label, data):
    """Sort the same data with both algorithms and print labeled results."""
    bubble_stats, merge_stats = {}, {}
    by_bubble = bubble_sort(data, counter=bubble_stats)
    by_merge = merge_sort(data, counter=merge_stats)

    print(f"{label}")
    print(f"    Original:    {data}")
    print(f"    Bubble sort: {by_bubble}  "
          f"({bubble_stats.get('comparisons', 0)} comparisons)")
    print(f"    Merge sort:  {by_merge}  "
          f"({merge_stats.get('comparisons', 0)} comparisons)")
    print(f"    Same result as sorted(): {by_bubble == by_merge == sorted(data)}")
    return by_bubble, by_merge


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    # Paldeck numbers of the same 12 Pals from Units 3-6, in the order my
    # server caught them (so they are out of number order).
    paldeck_numbers = [55, 1, 103, 17, 69, 2, 111, 5, 33, 100, 10, 26]
    run_both("Paldeck numbers in catch order (12 values):", paldeck_numbers)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # Levels of the Pals working at my base. Different values from
    # Dataset #1, and this one includes duplicates (two 8s and two 23s).
    base_levels = [23, 8, 41, 15, 8, 30, 50, 12, 23, 4]
    by_bubble, by_merge = run_both("Base Pal levels (10 values, with duplicates):",
                                   base_levels)
    print("    Comparison: both algorithms produced the identical list, and "
          "both kept the duplicate levels next to each other.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    print("\n1) Empty list")
    run_both("  []:", [])
    print("    Explanation: bubble sort's outer loop is range(-1), so it never runs. "
          "merge_sort hits the base case (len <= 1) right away. No errors.")

    print("\n2) Single-element list")
    run_both("  [42]:", [42])
    print("    Explanation: one item is already sorted. Neither sort makes a comparison.")

    print("\n3) Already sorted list (bubble sort's best case)")
    run_both("  sorted:", [1, 2, 5, 10, 17, 26, 33, 55])
    print("    Explanation: bubble sort made one pass with no swaps (7 comparisons) and "
          "stopped early. Merge sort still split and merged every level.")

    print("\n4) Reverse-sorted list (bubble sort's worst case)")
    run_both("  reversed:", [55, 33, 26, 17, 10, 5, 2, 1])
    print("    Explanation: every neighbor pair is out of order, so bubble sort swapped "
          "on every comparison: n(n-1)/2 = 28. Merge sort needed only 12.")

    print("\n5) All duplicate values")
    run_both("  duplicates:", [7, 7, 7, 7, 7])
    print("    Explanation: > never swaps equal values, so bubble sort stopped after one "
          "pass. Merge sort's <= took from the left each time.")

    print("\n6) Original list is not modified")
    original = [3, 1, 2]
    bubble_sort(original)
    merge_sort(original)
    print(f"    After both sorts, original is still {original}. "
          "Both functions copy the list before working on it.")

    print("\n7) Mixed types that cannot be compared")
    for name, sort in (("bubble_sort", bubble_sort), ("merge_sort", merge_sort)):
        try:
            sort([3, "Lamball", 1])
        except TypeError as error:
            print(f"    {name} raised TypeError: {error}")
    print("    Explanation: Python 3 cannot compare int and str, so both sorts fail "
          "fast instead of returning a wrongly ordered list.")

    # ===============================
    # Student addition: PERFORMANCE ANALYSIS
    # ===============================
    # Comparison counts are exact. Times are one run on my laptop and will
    # vary a little each run, but the growth pattern is what matters.

    print("\n=== PERFORMANCE ANALYSIS ===")
    random.seed(315)  # fixed seed so the random lists are the same every run

    print("\nRandom data (doubling n):")
    print(f"    {'n':>6} | {'bubble comps':>13} | {'bubble ms':>10} | "
          f"{'merge comps':>11} | {'merge ms':>8}")
    for n in (250, 500, 1000, 2000):
        data = [random.randint(1, 10_000) for _ in range(n)]
        b_stats, m_stats = {}, {}
        start = time.perf_counter()
        bubble_sort(data, counter=b_stats)
        b_ms = (time.perf_counter() - start) * 1000
        start = time.perf_counter()
        merge_sort(data, counter=m_stats)
        m_ms = (time.perf_counter() - start) * 1000
        print(f"    {n:>6} | {b_stats['comparisons']:>13,} | {b_ms:>10.2f} | "
              f"{m_stats['comparisons']:>11,} | {m_ms:>8.2f}")
    print("    Doubling n made bubble sort's work about 4x larger (O(n^2)),")
    print("    while merge sort's work only slightly more than doubled (O(n log n)).")

    print("\nOrdering matters for bubble sort (n = 2000):")
    n = 2000
    cases = {
        "already sorted": list(range(n)),
        "nearly sorted (1 swap)": list(range(n)),
        "reverse sorted": list(range(n, 0, -1)),
    }
    nearly = cases["nearly sorted (1 swap)"]
    nearly[1000], nearly[1001] = nearly[1001], nearly[1000]
    for label, data in cases.items():
        b_stats, m_stats = {}, {}
        bubble_sort(data, counter=b_stats)
        merge_sort(data, counter=m_stats)
        print(f"    {label:<24} bubble: {b_stats['comparisons']:>9,}   "
              f"merge: {m_stats['comparisons']:>6,}")
    print("    Bubble sort's early exit beat merge sort on sorted and nearly sorted")
    print("    data, but reverse order was its worst case. Merge sort stayed close to")
    print("    n log n no matter how the data started.")

    # ===============================
    # Student addition: REAL-WORLD SORTING EXAMPLE
    # ===============================
    # Sorting the Pal box by level for a "strongest Pals" screen. Several
    # Pals share a level, and the box should keep them in the order they
    # were caught. That is the stability requirement: a stable sort never
    # reorders items whose keys are equal.

    print("\n=== REAL-WORLD EXAMPLE: SORT THE PAL BOX BY LEVEL ===")
    # (name, level), listed in the order caught
    pal_box = [
        ("Chillet", 23), ("Lamball", 8), ("Grizzbolt", 41), ("Depresso", 15),
        ("Cattiva", 8), ("Anubis", 30), ("Jetragon", 50), ("Foxparks", 12),
        ("Mossanda", 23), ("Pengullet", 4),
    ]
    print("Catch order:", ", ".join(f"{p}({lv})" for p, lv in pal_box))

    def by_level(pal):
        return pal[1]

    for name, sort in (("Bubble sort", bubble_sort), ("Merge sort", merge_sort)):
        ranked = sort(pal_box, key=by_level)
        print(f"{name}:  " + ", ".join(f"{p}({lv})" for p, lv in ranked))

    print("Both sorts kept Lamball before Cattiva (both level 8) and Chillet before")
    print("Mossanda (both level 23), the same order they were caught. That is stability.")
    print("A streaming service needs the same property: titles with equal ratings")
    print("should stay in the order an earlier sort (like popularity) put them.")


if __name__ == "__main__":
    main()
