"""
DEMO 05 - Indexing and Slicing in List and Tuple
Run:  python 05_indexing_slicing.py
"""

students = ["andi", "budi", "cinta", "doni"]   # LIST
coordinate = (-6.2, 106.8)                      # TUPLE

# ---------------------------------------------------------------
# PART A: INDEXING  ->  list_or_tuple[index]
# ---------------------------------------------------------------
print("=== PART A: indexing ===")

# STEP 1: Access one element by its position (starts from 0)
nama = students[0]
print("students[0]   ->", nama)                 # andi

longitude = coordinate[1]
print("coordinate[1] ->", longitude)            # 106.8

# STEP 2: Bonus - negative index counts from the END
print("students[-1]  ->", students[-1])         # doni (last)
print("students[-2]  ->", students[-2])         # cinta

# STEP 3: Asking for an index that doesn't exist raises IndexError
try:
    print(students[10])
except IndexError as error:
    print("students[10] -> IndexError:", error)

# ---------------------------------------------------------------
# PART B: SLICING  ->  list_or_tuple[start:stop:step]
#   start = first index (included)
#   stop  = last index  (NOT included)
#   step  = jump size
# ---------------------------------------------------------------
print("\n=== PART B: slicing ===")
print("students =", students)

# STEP 4: from index 2 to the end
print("students[2:]    ->", students[2:])       # ['cinta', 'doni']

# STEP 5: from the beginning up to (not including) index 2
print("students[:2]    ->", students[:2])       # ['andi', 'budi']

# STEP 6: with step -> every 2nd item from index 0 up to 3
print("students[0:3:2] ->", students[0:3:2])    # ['andi', 'cinta']

# STEP 7: [:] -> copy of the whole thing
location = coordinate[:]
print("coordinate[:]   ->", location)           # (-6.2, 106.8)

# STEP 8: Bonus - reverse with step -1
print("students[::-1]  ->", students[::-1])

# STEP 9: Slicing returns the SAME type that you sliced
print("\ntype of list slice  :", type(students[1:3]))
print("type of tuple slice :", type(coordinate[:1]))
