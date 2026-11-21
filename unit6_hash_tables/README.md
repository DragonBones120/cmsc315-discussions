# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Implementation

### Scenario

I kept the Palworld theme from Units 3–5 and built a Pal box tracker for my server. The dictionary key was the Pal's name, and the value was a small dictionary holding its Paldeck number and how many the players had caught. This fixed the problem from Unit 5: my list was sorted by number, so looking up a Pal by name needed a linear search. With the name as the key, that lookup became O(1) on average.

### How to Run

From the repository root:

```
python unit6_hash_tables/unit6_discussion.py
```

### Design

| Section | What it did |
|---|---|
| Insert | Created an empty dict and added the same 12 Pals from earlier units. Comments explained how `hash(key)` picked the slot. |
| Lookup | Retrieved Chillet and Grizzbolt by name, then timed the same "find by name" question on 1,000,000 entries: a list scan vs. a dict lookup. |
| Update | Added 2 to Chillet's caught count and replaced Jetragon's whole value. Printed before and after to show the size stayed at 12. |
| Delete | Removed Depresso with `del` and Cattiva with `pop()`, which also returned the removed value. |
| Edge cases | Six cases (table below). |
| Collisions (my addition) | A small `ChainedHashTable` class with separate chaining and a predictable `simple_hash()` (sum of character codes), used to show collisions, load factor, and resizing. |

- **Why a separate collision demo:** a Python dict hides collisions, and the built-in `hash()` for strings is randomized each time Python starts, so the bucket numbers would change on every run. `simple_hash()` gave the same buckets every time, which made the collisions easy to explain. I made it weak on purpose.
- **Helper:** `show_box()` printed the dict one entry per line so the before/after views were easy to compare.

### Lookup Speed (1,000,000 entries)

| Method | Work | Time (one run, will vary) |
|---|---|---|
| List scan for `'Pal999999'` | 1,000,000 comparisons | 16.72 ms |
| Dict lookup for `'Pal999999'` | 1 hash + 1 key check | 0.015 µs (average of 100,000) |

### Edge Cases Tested

| Test | Result |
|---|---|
| Lookup of a missing key | `pal_box['Depresso']` raised `KeyError`. `.get()` returned `None`, and `in` returned `False`, both without crashing. |
| Delete of a missing key | `pop('Depresso', None)` returned `None` instead of raising `KeyError` the way `del` would. |
| Update of a missing key | Assigning to the typo `'Lambal'` silently created an 11th entry, because assignment can't tell an update from an insert. Checking with `in` first caught it. |
| Case sensitivity | `get('chillet')` returned `None` because `'chillet'` and `'Chillet'` hash differently. Normalizing input with `.title()` fixed it. |
| Empty dictionary | `len`, `get`, and `pop(key, None)` all worked safely on `{}`. |
| Unhashable key | A list key raised `TypeError: unhashable type: 'list'`. A tuple worked because tuples are immutable. |

### Collisions

With 12 Pals in 8 buckets (load factor 1.50), three buckets had collisions and the longest chain was 3 (Foxparks, Direhowl, Mossanda). Looking up Mossanda took 3 comparisons instead of 1. Lamball and its anagram "Llamabl" both hashed to 693, which showed why a sum-of-characters hash is a bad choice. After I resized to 32 buckets (load factor 0.38), the longest chain dropped to 2 and Mossanda took 1 comparison.

### Observations

- Insert, lookup, update, and delete were all O(1) on average because each one hashed the key and went straight to its slot.
- Collisions were what made hash tables slower. Each extra key in a bucket was one more comparison. In the worst case, with every key in one bucket, a lookup would be the same O(n) linear search from Unit 5.
- Keeping the load factor low (by resizing) and using a hash that spreads keys evenly were what kept lookups close to O(1). Python's dict does both automatically.
- Hash tables gave up ordering in exchange for speed. They couldn't answer "which Pals are numbered 50–100?" without checking every entry. My Unit 4 BST could do that.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.