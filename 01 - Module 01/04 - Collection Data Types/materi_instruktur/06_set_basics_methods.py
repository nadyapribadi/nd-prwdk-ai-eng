"""
DEMO 06 - Python Set (basics, methods, functions)
Run:  python 06_set_basics_methods.py

NOTE: sets are UNORDERED, so the printed order of items can differ
between runs. That is normal!
"""

# ---------------------------------------------------------------
# PART A: Why set? Remove duplicates automatically
# ---------------------------------------------------------------
print("=== PART A: set keeps only unique values ===")

# STEP 1: A list with duplicates (some students registered twice)
registrations = ["andi", "budi", "citra", "andi", "doni", "efraim", "citra"]
print("list (with duplicates):", registrations)
print("len(list)             :", len(registrations))

# STEP 2: Convert to a set -> duplicates disappear
unique_students = set(registrations)
print("set (unique values)   :", unique_students)
print("len(set)              :", len(unique_students))

# ---------------------------------------------------------------
# PART B: Creating sets
# ---------------------------------------------------------------
print("\n=== PART B: creating sets ===")

# STEP 3: Written with { ... }
attendance = {"andi", "efraim", "cinta", "budi"}
print("attendance =", attendance)

# STEP 4: No index! Sets are unordered
try:
    print(attendance[0])
except TypeError as error:
    print("attendance[0] -> TypeError:", error)

# STEP 5: Empty set -> must use set()  ( {} would create an empty DICTIONARY )
empty_set = set()
print("set() ->", empty_set, type(empty_set))
print("{}    ->", {}, type({}), "(this is a dict, not a set!)")

# STEP 6: A set cannot contain another normal set -> use frozenset()
groups = {
    frozenset({"andi", "budi"}),
    frozenset({"cinta", "doni"}),
    frozenset({"efraim"}),
}
print("groups (set of frozensets) =", groups)

try:
    bad = {{"andi"}, {"budi"}}
except TypeError as error:
    print("set inside set -> TypeError:", error)

# ---------------------------------------------------------------
# PART C: Set methods
# ---------------------------------------------------------------
print("\n=== PART C: methods ===")
favorite_movies = {"Inception", "Interstellar", "Spiderman: No Way Home", "Insidious"}
print("start           :", favorite_movies)

# STEP 7: add() -> add ONE item
favorite_movies.add("The Hulk")
print("add('The Hulk') :", favorite_movies)

# STEP 8: update() -> add ALL items from another iterable
favorite_movies.update(["The Matrix", "Searching"])
print("update([...])   :", favorite_movies)

# STEP 9: remove() -> remove by value, ERROR if not found
favorite_movies.remove("Spiderman: No Way Home")
print("remove(...)     :", favorite_movies)
try:
    favorite_movies.remove("La La Land")
except KeyError as error:
    print("remove('La La Land') -> KeyError:", error)

# STEP 10: discard() -> remove by value, NO error if not found
favorite_movies.discard("La La Land")
print("discard('La La Land') -> no error, set unchanged")

# STEP 11: pop() -> remove and return a RANDOM item
discarded = favorite_movies.pop()
print("pop()           :", discarded, "was removed (random)")
print("after pop       :", favorite_movies)

# STEP 12: copy() -> shallow copy
backup = favorite_movies.copy()
print("copy()          :", backup)

# STEP 13: clear() -> remove everything
favorite_movies.clear()
print("clear()         :", favorite_movies)
print("backup still has:", backup)

# STEP 14: len() -> number of items
print("len(backup)     :", len(backup))
