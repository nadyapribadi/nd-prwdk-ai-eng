"""
DEMO 00 - Overview of Python Collection Data Types
Run:  python 00_collection_overview.py
"""
# STEP 1: Create one example of each collection type
my_range = range(5)                      # sequence, immutable
my_tuple = (1, 2, 3)                     # sequence, immutable
my_list = [1, 2, 3]                      # sequence, mutable
my_dict = {"a": 1, "b": 2}               # mapping,  mutable
my_set = {1, 2, 3}                       # set,      mutable
my_frozenset = frozenset({1, 2, 3})      # set,      immutable

# STEP 2: Print the type (class) of each one
print("=== STEP 2: class of each collection ===")
for name, obj in [
    ("range", my_range),
    ("tuple", my_tuple),
    ("list", my_list),
    ("dict", my_dict),
    ("set", my_set),
    ("frozenset", my_frozenset),
]:
    print(f"{name:10} -> {type(obj)}")

# STEP 3: Prove which ones are mutable (can be changed after creation)
print("\n=== STEP 3: mutable or not? ===")

my_list.append(4)
print("list      : append worked ->", my_list)
my_dict["c"] = 3
print("dict      : add key worked ->", my_dict)

my_set.add(4)
print("set       : add worked ->", my_set)

try:
    my_tuple[0] = 99
except TypeError as error:
    print("tuple     : cannot change ->", error)

try:
    my_frozenset.add(4)
except AttributeError as error:
    print("frozenset : cannot change ->", error)

try:
    my_range[0] = 99
except TypeError as error:
    print("range     : cannot change ->", error)

