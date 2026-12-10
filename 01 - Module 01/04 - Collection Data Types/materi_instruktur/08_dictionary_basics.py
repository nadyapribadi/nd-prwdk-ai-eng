"""
DEMO 08 - Python Dictionary Basics
Run:  python 08_dictionary_basics.py
"""

# ---------------------------------------------------------------
# PART A: Why dictionary? Look up a value by its KEY
# ---------------------------------------------------------------
print("=== PART A: why dictionary ===")

# STEP 1: With a list it is hard to find a name from an ID
names = ["andi", "budi", "citra"]
ids = ["UG10217092", "UG10217002", "G10217009"]
position = ids.index("UG10217002")        # need two lists + a search
print("List way      :", names[position])

# STEP 2: With a dictionary, the ID (key) points straight to the name (value)
students = {
    "UG10217092": "andi",
    "UG10217002": "budi",
    "G10217009": "citra",
}
print("Dictionary way:", students["UG10217002"])

# ---------------------------------------------------------------
# PART B: Creating dictionaries
# ---------------------------------------------------------------
print("\n=== PART B: creating a dictionary ===")

# STEP 3: Written with { key: value, ... }
student_data = {"name": "andi", "grade": 12, "is_graduate": False}
print("student_data =", student_data)
print("type         =", type(student_data))

# STEP 4: Keys must be UNIQUE, values may be duplicated
more_students = {"a1": "andi", "a2": "andi", "a3": "budi"}
print("duplicate values are OK :", more_students)

duplicate_keys = {"a1": "andi", "a1": "budi"}
print("duplicate keys -> the last one wins:", duplicate_keys)

# STEP 5: Empty dictionary - two ways
print("\ndict() ->", dict())
print("{}     ->", {})

# STEP 6: Values can be ANY type: str, float, bool, list, even another dict
sample = {
    "text": "hello",
    "num": 3.14,
    "flag": True,
    "list": [1, 2],
    "dict": {"x": 10},
}
print("\nsample =", sample)
for key, value in sample.items():
    print(f"  {key:5} -> {type(value).__name__}")
print("sample['dict']['x'] ->", sample["dict"]["x"])   # nested access

# ---------------------------------------------------------------
# PART C: Key, Value, Item
# ---------------------------------------------------------------
print("\n=== PART C: key, value, item ===")
student_data = {
    "name": "andi",
    "age": 20,
    "major": "physics",
    "gpa": 3.2,
    "is_graduated": False,
}

# STEP 7: an ITEM is one KEY-VALUE pair
for key, value in student_data.items():
    print(f"item -> key: {key!r:15} value: {value!r}")
