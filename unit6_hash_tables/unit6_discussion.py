"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""

import time


# ---------------------------------------------------------------------
# Student-added helpers
# ---------------------------------------------------------------------

def show_box(box, title):
    """Print the Pal box one entry per line so before/after is easy to compare."""
    print(f"{title} ({len(box)} entries):")
    if not box:
        print("    (empty)")
    for name, info in box.items():
        print(f"    {name:<10} -> No. {info['number']:>3}, caught: {info['caught']}")


def simple_hash(key):
    """
    A small, predictable hash function for the collision demo: add up the
    character codes of the string.

    Python's real hash() for strings is randomized each time the program
    starts (for security), so the bucket numbers would change on every run.
    This one gives the same numbers every time, which makes the collisions
    easy to see and explain. It is a weak hash on purpose: anagrams and
    names with similar letters land in the same bucket.
    """
    return sum(ord(ch) for ch in key)


class ChainedHashTable:
    """
    A tiny hash table built by hand to show what a dict hides.

    Each bucket is a list of (key, value) pairs. When two keys hash to the
    same bucket (a collision), the new pair is appended to that bucket's
    list. This is called separate chaining. Python's dict uses a different
    strategy (open addressing: it probes for another empty slot), but the
    performance lesson is the same: collisions mean extra comparisons.
    """

    def __init__(self, bucket_count):
        self.buckets = [[] for _ in range(bucket_count)]
        self.size = 0

    def _index(self, key):
        # The hash value is reduced to a valid bucket number with modulo.
        return simple_hash(key) % len(self.buckets)

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)  # same key: replace, don't duplicate
                return
        bucket.append((key, value))
        self.size += 1

    def get(self, key):
        """Return (value, comparisons). value is None if the key is missing."""
        comparisons = 0
        for existing_key, value in self.buckets[self._index(key)]:
            comparisons += 1
            if existing_key == key:
                return value, comparisons
        return None, comparisons

    def load_factor(self):
        # Load factor = entries / buckets. Above ~0.7, collisions get common.
        return self.size / len(self.buckets)

    def resize(self, new_bucket_count):
        """Rehash every entry into a bigger table (what a dict does as it grows)."""
        old_pairs = [pair for bucket in self.buckets for pair in bucket]
        self.buckets = [[] for _ in range(new_bucket_count)]
        self.size = 0
        for key, value in old_pairs:
            self.put(key, value)

    def show(self):
        for i, bucket in enumerate(self.buckets):
            keys = [key for key, _ in bucket]
            note = "  <-- collision" if len(bucket) > 1 else ""
            print(f"    bucket {i:>2}: {keys}{note}")
        longest = max(len(b) for b in self.buckets)
        used = sum(1 for b in self.buckets if b)
        print(f"    entries={self.size}, buckets={len(self.buckets)}, "
              f"load factor={self.load_factor():.2f}, "
              f"buckets used={used}, longest chain={longest}")


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")
    print("Scenario: a Pal box tracker for my Palworld server.")
    print("Key = Pal name, value = Paldeck number + how many the players have caught.")
    print("In Unit 5, finding a Pal by NAME needed a linear search because my list")
    print("was sorted by number. A dictionary keyed by name fixes that.")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    # A Python dict is a hash table. On insert, Python calls hash(key) to
    # turn the key into a large integer, then uses that integer to pick a
    # slot in an internal array. The value is stored in that slot next to
    # the key. Because the slot is computed from the key instead of found by
    # scanning, an insert takes O(1) time on average, no matter how many
    # entries are already stored.
    # Keys must be hashable (immutable), like strings, numbers, and tuples.
    # Keys are unique; values can repeat.
    pal_box = {}

    print("\n=== INSERT OPERATIONS ===")
    # Same 12 Pals from Units 3-5. Each value is a small dict of its own.
    starting_pals = [
        ("Lamball", 1, 14), ("Cattiva", 2, 9), ("Foxparks", 5, 6),
        ("Pengullet", 10, 4), ("Depresso", 17, 3), ("Direhowl", 26, 5),
        ("Mossanda", 33, 2), ("Chillet", 55, 3), ("Lovander", 69, 1),
        ("Anubis", 100, 2), ("Grizzbolt", 103, 1), ("Jetragon", 111, 1),
    ]
    for name, number, caught in starting_pals:
        pal_box[name] = {"number": number, "caught": caught}  # O(1) insert
        print(f"  Inserted {name:<10} (hash bucket chosen from hash('{name}'))")
    print()
    show_box(pal_box, "  Pal box after inserts")

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    # A lookup repeats the insert math: hash the key, jump to that slot, and
    # confirm the stored key matches (==). No other entries are checked, so
    # the cost does not grow with the size of the box. This is the O(1)
    # average-case lookup that linear search (O(n)) and binary search
    # (O(log n), and only on sorted data) could not give me in Unit 5.
    for name in ["Chillet", "Grizzbolt"]:
        info = pal_box[name]
        print(f"  pal_box['{name}'] -> No. {info['number']}, caught: {info['caught']}")

    # Speed check: the same "find by name" question on a large dataset.
    # The list version must scan; the dict version hashes straight to the slot.
    n = 1_000_000
    big_list = [(f"Pal{i}", i) for i in range(n)]
    big_dict = {name: number for name, number in big_list}
    target = f"Pal{n - 1}"  # worst case for the list: the last item
    start = time.perf_counter()
    for name, number in big_list:
        if name == target:
            break
    list_ms = (time.perf_counter() - start) * 1000
    reps = 100_000
    start = time.perf_counter()
    for _ in range(reps):
        _ = big_dict[target]
    dict_us = (time.perf_counter() - start) / reps * 1_000_000
    print(f"\n  Finding '{target}' among {n:,} entries (times vary by machine):")
    print(f"    list scan  : {n:,} comparisons, {list_ms:.2f} ms")
    print(f"    dict lookup: 1 hash + 1 key check, {dict_us:.3f} µs (avg of {reps:,})")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    # Assigning to a key that already exists does NOT add a second entry.
    # Python hashes the key, finds the existing slot, sees the keys match,
    # and replaces only the value. The size of the dict stays the same.
    show_box(pal_box, "  Before")
    print("\n  A player caught 2 more Chillet, and Jetragon's entry was replaced outright.")
    pal_box["Chillet"]["caught"] += 2                      # change part of a value
    pal_box["Jetragon"] = {"number": 111, "caught": 2}     # replace the whole value
    show_box(pal_box, "  After")
    print("  Still 12 entries: updating an existing key never creates a duplicate.")

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    # del hashes the key, finds its slot, and removes the key and value
    # together in O(1) average time. Inside CPython the slot is marked as a
    # "dummy" (deleted) instead of truly emptied, so later lookups that
    # probed past it can still find keys stored further along.
    show_box(pal_box, "  Before")
    print("\n  Players released all their Depresso and traded away Cattiva.")
    del pal_box["Depresso"]
    released = pal_box.pop("Cattiva")  # pop() deletes AND returns the value
    print(f"  pop('Cattiva') returned {released}")
    show_box(pal_box, "  After")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")

    # 1. Lookup a missing key. Square brackets raise KeyError, which would
    #    crash the program. .get() returns a default instead.
    print("  1) Lookup of a missing key ('Depresso' was deleted):")
    try:
        pal_box["Depresso"]
    except KeyError as err:
        print(f"     pal_box['Depresso'] raised KeyError: {err}")
    print(f"     pal_box.get('Depresso') -> {pal_box.get('Depresso')}")
    print(f"     'Depresso' in pal_box -> {'Depresso' in pal_box}  (also O(1))")

    # 2. Delete a missing key safely. del would raise KeyError;
    #    pop(key, default) just returns the default.
    print("  2) Delete of a missing key:")
    result = pal_box.pop("Depresso", None)
    print(f"     pal_box.pop('Depresso', None) -> {result}, nothing crashed")

    # 3. "Update" a missing key. Assignment can't tell an update from an
    #    insert, so a typo quietly creates a new entry. Checking with `in`
    #    first catches it.
    print("  3) Updating a key that doesn't exist (typo 'Lambal'):")
    before = len(pal_box)
    pal_box["Lambal"] = {"number": 1, "caught": 15}
    print(f"     Size went from {before} to {len(pal_box)}: a new, wrong entry was added.")
    del pal_box["Lambal"]
    if "Lambal" in pal_box:
        pal_box["Lambal"]["caught"] += 1
    else:
        print("     With an `in` check first: 'Lambal' not found, update skipped.")

    # 4. Keys are case-sensitive. 'chillet' and 'Chillet' hash differently,
    #    so player input is normalized with .title() before the lookup.
    print("  4) Case-sensitive keys (player typed 'chillet'):")
    print(f"     pal_box.get('chillet') -> {pal_box.get('chillet')}")
    print(f"     pal_box.get('chillet'.title()) -> {pal_box.get('chillet'.title())}")

    # 5. Empty dictionary. Every operation is still safe as long as the
    #    missing-key-safe versions are used.
    print("  5) Empty dictionary:")
    empty_box = {}
    print(f"     len={len(empty_box)}, get('Anubis')={empty_box.get('Anubis')}, "
          f"pop('Anubis', None)={empty_box.pop('Anubis', None)}, bool={bool(empty_box)}")

    # 6. Unhashable key. A list can change after it is stored, which would
    #    change its hash and "lose" the entry, so Python refuses it.
    print("  6) Unhashable key:")
    try:
        pal_box[["Anubis", "Grizzbolt"]] = "team"
    except TypeError as err:
        print(f"     Using a list as a key raised TypeError: {err}")
    pal_box[("Anubis", "Grizzbolt")] = "team"  # a tuple is immutable, so it works
    print("     A tuple key ('Anubis', 'Grizzbolt') worked because tuples are immutable.")
    del pal_box[("Anubis", "Grizzbolt")]

    # ===============================
    # Student addition: COLLISIONS
    # ===============================
    # A dict hides collisions, so this section uses the small hand-built
    # ChainedHashTable above to show them.
    print("\n=== COLLISIONS (student addition) ===")
    table = ChainedHashTable(8)
    for name, number, _ in starting_pals:
        table.put(name, number)
    print("  12 Pals in only 8 buckets, using simple_hash() = sum of character codes:")
    table.show()

    # The worst lookup is the key at the end of the longest chain.
    worst_name, worst_cost = None, 0
    for name, _, _ in starting_pals:
        _, cost = table.get(name)
        if cost > worst_cost:
            worst_name, worst_cost = name, cost
    print(f"  Worst lookup: '{worst_name}' took {worst_cost} comparisons in its bucket.")

    # Anagrams always collide under a sum-of-characters hash.
    print(f"  simple_hash('Lamball')={simple_hash('Lamball')}, "
          f"simple_hash('Llamabl')={simple_hash('Llamabl')}  (anagrams collide)")

    # Resizing lowers the load factor, which spreads keys out and shortens chains.
    table.resize(32)
    print("\n  After resizing to 32 buckets (rehashing every entry):")
    table.show()
    _, cost = table.get(worst_name)
    print(f"  '{worst_name}' now takes {cost} comparison(s).")

    # Worst case: a hash that sends every key to the same bucket turns the
    # hash table into one long list, and lookups become O(n) linear search.
    print("\n  Worst case: if every key landed in one bucket, a lookup would check")
    print(f"  up to {len(starting_pals)} keys, which is the same as the linear search from Unit 5.")


if __name__ == "__main__":
    main()
