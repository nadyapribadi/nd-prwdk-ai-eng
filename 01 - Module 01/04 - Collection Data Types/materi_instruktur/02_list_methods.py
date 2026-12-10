"""
DEMO 02 - Python List Methods and Functions
Run:  python 02_list_methods.py
"""

fruits = ["apple", "cherry", "banana"]
vegetables = ["spinach"]
numbers = [1, 2, 3]

# ---------------------------------------------------------------
# PART A: Functions  (len, sorted)
# ---------------------------------------------------------------
print("=== PART A: functions ===")

# STEP 1: len() -> number of items
print("len(numbers)   ->", len(numbers))           # 3

# STEP 2: sorted() -> returns a NEW sorted list (original is untouched)
print("sorted(fruits) ->", sorted(fruits))         # ['apple', 'banana', 'cherry']
print("fruits is still ->", fruits)

# ---------------------------------------------------------------
# PART B: Adding items  (append, insert)
# ---------------------------------------------------------------
print("\n=== PART B: adding items ===")

# STEP 3: append() -> add to the END
fruits.append("orange")
print("append('orange')  ->", fruits)

# STEP 4: insert(index, item) -> add at a specific position
numbers.insert(1, 1.5)
print("insert(1, 1.5)    ->", numbers)

# ---------------------------------------------------------------
# PART C: Removing items  (remove, pop, clear)
# ---------------------------------------------------------------
print("\n=== PART C: removing items ===")

# STEP 5: remove(value) -> remove the first matching VALUE
numbers.remove(1.5)
print("remove(1.5)       ->", numbers)

# STEP 6: pop() -> remove by INDEX (last item if no index) and return it
removed = fruits.pop()
print("pop()             ->", fruits, "| removed:", removed)

removed = fruits.pop(0)
print("pop(0)            ->", fruits, "| removed:", removed)

# STEP 7: clear() -> remove everything
vegetables.clear()
print("clear()           ->", vegetables)

# ---------------------------------------------------------------
# PART D: copy() vs reference
# ---------------------------------------------------------------
print("\n=== PART D: copy() vs reference ===")

# STEP 8: WITHOUT copy -> both names point to the SAME list in memory
vegetables = ["spinach"]
new_vegetables = vegetables              # just another name, no copy!
new_vegetables.append("carrot")
print("Without .copy():")
print("  vegetables     ->", vegetables)      # ['spinach', 'carrot']  (changed too!)
print("  new_vegetables ->", new_vegetables)
print("  same object?   ->", vegetables is new_vegetables)

# STEP 9: WITH copy -> a different list in memory
vegetables = ["spinach"]
new_vegetables = vegetables.copy()
new_vegetables.append("carrot")
print("With .copy():")
print("  vegetables     ->", vegetables)      # ['spinach']  (unchanged)
print("  new_vegetables ->", new_vegetables)
print("  same object?   ->", vegetables is new_vegetables)

# ---------------------------------------------------------------
# PART E: extend() vs append()
# ---------------------------------------------------------------
print("\n=== PART E: extend() vs append() ===")

# STEP 10: append() adds the whole list as ONE single item
list_A = [1, 2, 3]
list_B = [4, 5, 6]
list_B.append(list_A)
print("append(list_A) ->", list_B)          # [4, 5, 6, [1, 2, 3]]

# STEP 11: extend() adds EACH item of the other list
list_A = [1, 2, 3]
list_B = [4, 5, 6]
list_B.extend(list_A)
print("extend(list_A) ->", list_B)          # [4, 5, 6, 1, 2, 3]
