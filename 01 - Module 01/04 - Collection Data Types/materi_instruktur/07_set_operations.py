"""
DEMO 07 - Python Set Operations (math-style operations on sets)
Run:  python 07_set_operations.py

Tip: sets are unordered, so we use sorted() when printing to keep
the output stable and easy to read.
"""


def show(label, result):
    """Helper: print a set in sorted order, or print a bool as it is."""
    if isinstance(result, set):
        result = sorted(result)
    print(f"{label:35} -> {result}")


# ---------------------------------------------------------------
# PART A: Combining / comparing two sets
# ---------------------------------------------------------------
print("=== PART A: union, intersection, difference, symmetric difference ===")

# STEP 1: Two example sets
A = {"a", "b", "c"}
B = {"b", "c", "d"}
print("A =", sorted(A))
print("B =", sorted(B))
print()

# STEP 2: union -> everything in A or B or both
show("A.union(B)", A.union(B))
show("A | B", A | B)

# STEP 3: intersection -> only what is in BOTH
show("A.intersection(B)", A.intersection(B))
show("A & B", A & B)

# STEP 4: difference -> in A but NOT in B   (order matters!)
show("A.difference(B)", A.difference(B))
show("A - B", A - B)
show("B - A", B - A)

# STEP 5: symmetric difference -> in A or B, but NOT in both
show("A.symmetric_difference(B)", A.symmetric_difference(B))
show("A ^ B", A ^ B)

# ---------------------------------------------------------------
# PART B: Subset and superset
# ---------------------------------------------------------------
print("\n=== PART B: subset / superset ===")

# STEP 6: Example sets
A = {"a", "b"}
B = {"a", "b", "c", "d"}
C = {"b", "c"}
print("A =", sorted(A))
print("B =", sorted(B))
print("C =", sorted(C))
print()

# STEP 7: issubset -> are ALL elements of the left set inside the right set?
show("A.issubset(B)", A.issubset(B))     # True
show("A <= B", A <= B)                   # True
show("C.issubset(B)", C.issubset(B))     # True
show("B.issubset(A)", B.issubset(A))     # False

# STEP 8: issuperset -> does the left set contain ALL elements of the right set?
show("B.issuperset(A)", B.issuperset(A))  # True
show("B >= A", B >= A)                    # True
show("B.issuperset(C)", B.issuperset(C))  # True
show("A.issuperset(B)", A.issuperset(B))  # False

# ---------------------------------------------------------------
# PART C: Proper subset / proper superset (must NOT be equal)
# ---------------------------------------------------------------
print("\n=== PART C: proper subset / proper superset ===")

# STEP 9: Example sets (D has the same elements as A)
A = {"a", "b"}
B = {"a", "b", "c", "d"}
D = {"a", "b"}

# STEP 10: '<' -> subset AND not equal
show("A < B   (proper subset)", A < B)    # True
show("A < D   (same sets)", A < D)        # False - equal, so not "proper"
show("A < A   (same set)", A < A)         # False

# STEP 11: '>' -> superset AND not equal
show("B > A   (proper superset)", B > A)  # True
show("A > D   (same sets)", A > D)        # False
show("A > B", A > B)                      # False

# ---------------------------------------------------------------
# PART D: Real-life example
# ---------------------------------------------------------------
print("\n=== PART D: real-life example ===")
python_class = {"andi", "budi", "cinta", "doni"}
sql_class = {"cinta", "doni", "efraim"}

show("Joined both classes (union)", python_class | sql_class)
show("Joined BOTH classes (intersection)", python_class & sql_class)
show("Python only (difference)", python_class - sql_class)
show("Joined only ONE class (sym. diff.)", python_class ^ sql_class)
