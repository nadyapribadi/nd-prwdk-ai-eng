"""
DEMO 09 - Python Dictionary Methods and Functions
Run:  python 09_dictionary_methods.py
"""

# STEP 1: Starting dictionary
student_data = {
    "name": "andi",
    "age": 20,
    "major": "physics",
    "gpa": 3.2,
    "is_graduated": False,
}
print("start ->", student_data)

# ---------------------------------------------------------------
# PART A: Adding / updating
# ---------------------------------------------------------------
print("\n=== PART A: adding / updating ===")

# STEP 2: update() -> add NEW keys and/or change EXISTING keys
student_data.update({"gpa": 3.5, "is_active": True})
print("update({'gpa': 3.5, 'is_active': True})")
print("  ->", student_data)
#   'gpa' already existed -> changed to 3.5
#   'is_active' was new   -> added

# STEP 3: setdefault() -> return value of key; if missing, insert it with default
result = student_data.setdefault("minor", "mathematics")
print("setdefault('minor', 'mathematics') returned:", result)
print("  ->", student_data)

result = student_data.setdefault("major", "chemistry")   # already exists
print("setdefault('major', 'chemistry') returned:", result, "(unchanged!)")

# ---------------------------------------------------------------
# PART B: Retrieving data
# ---------------------------------------------------------------
print("\n=== PART B: retrieving data ===")

# STEP 4: get() -> value of a key (no error if missing)
print("get('age')           ->", student_data.get("age"))
print("get('hobby')         ->", student_data.get("hobby"))              # None
print("get('hobby', 'none') ->", student_data.get("hobby", "none"))     # default

# STEP 5: keys(), values(), items()
print("keys()   ->", student_data.keys())
print("values() ->", student_data.values())
print("items()  ->", student_data.items())

# STEP 6: Convert views into a normal list if you need one
print("list(keys()) ->", list(student_data.keys()))

# ---------------------------------------------------------------
# PART C: Functions
# ---------------------------------------------------------------
print("\n=== PART C: functions ===")

# STEP 7: len() -> number of key-value pairs
print("len(student_data)    ->", len(student_data))

# STEP 8: sorted() -> sorted LIST of the KEYS
print("sorted(student_data) ->", sorted(student_data))

# ---------------------------------------------------------------
# PART D: Removing
# ---------------------------------------------------------------
print("\n=== PART D: removing ===")

# STEP 9: pop(key) -> remove that key and return its value
removed = student_data.pop("is_graduated")
print("pop('is_graduated') returned:", removed)
print("  ->", student_data)

# STEP 10: popitem() -> remove and return the LAST inserted pair
pop_item = student_data.popitem()
print("popitem() returned:", pop_item)       # ('minor', 'mathematics')
print("  ->", student_data)

# STEP 11: copy() -> shallow copy (independent dictionary)
backup = student_data.copy()
print("copy() ->", backup)

# STEP 12: clear() -> remove everything
student_data.clear()
print("clear() ->", student_data)
print("backup still has data ->", backup)
