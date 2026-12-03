"""
DEMO 03 - List Comprehension
Run:  python 03_list_comprehension.py

Syntax:  newlist = [expression for item in iterable if condition]
"""

fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# STEP 1: GOAL - new list with only fruits containing the letter 'a', in UPPERCASE

# STEP 2: WITHOUT list comprehension (the long way, 4 lines)
print("=== WITHOUT list comprehension ===")
fruit_with_a = []                        # 2a. start with an empty list
for fruit in fruits:                     # 2b. loop through every fruit
    if "a" in fruit:                     # 2c. keep only if it contains 'a'
        fruit_with_a.append(fruit.upper())  # 2d. uppercase it and add to list
print(fruit_with_a)                      # ['APPLE', 'BANANA', 'DATE']

# STEP 3: WITH list comprehension (one line)
print("\n=== WITH list comprehension ===")
fruit_with_a = [fruit.upper() for fruit in fruits if "a" in fruit]
print(fruit_with_a)                      # ['APPLE', 'BANANA', 'DATE']

# STEP 4: Read the one-liner piece by piece
#   [ fruit.upper()   for fruit in fruits   if 'a' in fruit ]
#     ^ (3) expression  ^ (1) iterate         ^ (2) filter
#   (1) iterate every element in `fruits`, store it in `fruit`
#   (2) filter: keep only if `fruit` contains 'a'
#   (3) expression: make `fruit` uppercase with .upper()
print("\n=== Step-by-step trace ===")
for fruit in fruits:
    passes = "a" in fruit
    print(f"{fruit:12} contains 'a'? {passes!s:5} -> {fruit.upper() if passes else 'skipped'}")

# STEP 5: Extra examples to practice
print("\n=== Extra examples ===")
numbers = [1, 2, 3, 4, 5, 6]
print("squares       :", [n ** 2 for n in numbers])
print("even numbers  :", [n for n in numbers if n % 2 == 0])
print("name lengths  :", [len(f) for f in fruits])
