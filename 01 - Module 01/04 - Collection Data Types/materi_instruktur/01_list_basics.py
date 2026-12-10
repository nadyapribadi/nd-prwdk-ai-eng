"""
DEMO 01 - Python List Basics
Run:  python 01_list_basics.py
"""

# STEP 1: The problem - separate variables don't scale
print("=== STEP 1: why we need a list ===")
student_A = "andi"
student_B = "budi"
student_C = "cinta"
print(student_A, student_B, student_C)
print("This is fine for 3 students... but what about 100 students?")

# STEP 2: The solution - one variable, many values, written with [ ... ]
print("\n=== STEP 2: create a list ===")
students = ["andi", "budi", "cinta"]
print("students =", students)
print("type     =", type(students))

# STEP 3: Every item has an index, starting from ZERO
print("\n=== STEP 3: index starts from 0 ===")
for index, name in enumerate(students):
    print(f"index {index} -> {name}")
    
    
# STEP 4: Empty list - two ways to create it
print("\n=== STEP 4: empty list ===")
empty_list_1 = list()
empty_list_2 = []
print("list()  ->", empty_list_1)
print("[]      ->", empty_list_2)

# STEP 5: A list can hold ANY type of data, even another list
print("\n=== STEP 5: mixed + nested list ===")
mixed_list = [1, "andi", [2.5, range(10)]]
print("mixed_list =", mixed_list)
print("types inside:")
print("  mixed_list[0] ->", type(mixed_list[0]))   # int
print("  mixed_list[1] ->", type(mixed_list[1]))   # str
print("  mixed_list[2] ->", type(mixed_list[2]))   # list (nested)
print("  mixed_list[2][0] ->", mixed_list[2][0])   # 2.5 (index twice for nested)

# STEP 6: A list is MUTABLE - we can change items after creation
print("\n=== STEP 6: lists are mutable ===")
students[1] = "bagas"
print("after students[1] = 'bagas' ->", students)
