"""
DEMO 10 - Accessing and Updating Values in a Python Dictionary
Run:  python 10_dictionary_access_update.py
"""

student_data = {
    "name": "andi",
    "age": 20,
    "major": "physics",
    "gpa": 3.2,
    "is_graduated": False,
    "courses": ["calculus", "classical mechanics"],
}

# ---------------------------------------------------------------
# PART A: Accessing values
# ---------------------------------------------------------------
print("=== PART A: accessing values ===")

# STEP 1: dictionary["key"]
age = student_data["age"]
print('student_data["age"] ->', age)             # 20

# STEP 2: a key that does not exist -> KeyError
try:
    is_active = student_data["is_active"]
except KeyError as error:
    print('student_data["is_active"] -> KeyError:', error)

# STEP 3: .get(key, default_value) -> safe, never raises KeyError
is_active = student_data.get("is_active", False)
print('student_data.get("is_active", False) ->', is_active)
print("(False came from the DEFAULT, because the key does not exist)")

# STEP 4: Check first with `in`, then access
if "major" in student_data:
    print('"major" exists ->', student_data["major"])

# ---------------------------------------------------------------
# PART B: Updating values
# ---------------------------------------------------------------
print("\n=== PART B: updating values ===")

# STEP 5: dictionary["key"] = new_value
print("before:", student_data["is_graduated"])
student_data["is_graduated"] = True
print("after :", student_data["is_graduated"])
print(student_data)

# STEP 6: Assigning to a NEW key adds a new item
student_data["is_active"] = True
print("\nadded new key 'is_active' ->", student_data)

# STEP 7: Values that are lists can be changed with list methods
student_data["courses"].append("thermodynamics")
print("\nappended a course ->", student_data["courses"])

# STEP 8: Delete a key with `del`
del student_data["is_active"]
print("\ndeleted 'is_active' ->", student_data)
