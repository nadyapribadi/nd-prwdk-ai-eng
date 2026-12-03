"""
DEMO 04 - Python Tuple (basics, methods, functions)
Run:  python 04_tuple.py
"""

# STEP 1: Why tuple? Data that should NEVER change
print("=== STEP 1: create tuples with ( ... ) ===")
jakarta_geolocation = (-6.200000, 106.816666)   # (latitude, longitude)
orange_rgb = (255, 128, 0)                      # (red, green, blue)
print("jakarta_geolocation =", jakarta_geolocation)
print("orange_rgb          =", orange_rgb)
print("type                =", type(jakarta_geolocation))

# STEP 2: Index starts from zero, just like a list
print("\n=== STEP 2: index starts from 0 ===")
print("latitude  (index 0) ->", jakarta_geolocation[0])
print("longitude (index 1) ->", jakarta_geolocation[1])

# STEP 3: Tuples are read-only (immutable)
print("\n=== STEP 3: tuple cannot be modified ===")
try:
    jakarta_geolocation[0] = -7.0
except TypeError as error:
    print("TypeError ->", error)

# STEP 4: Empty tuple - two ways
print("\n=== STEP 4: empty tuple ===")
print("tuple() ->", tuple())
print("()      ->", ())

# STEP 5: A tuple can hold any type, even another tuple
print("\n=== STEP 5: nested tuple ===")
nested_tuple = (1, (2, 3, 4), ("a", "b"))
print("nested_tuple =", nested_tuple)
print("nested_tuple[1]    ->", nested_tuple[1])
print("nested_tuple[1][2] ->", nested_tuple[1][2])

# STEP 6: Bonus gotcha - a tuple with ONE item needs a trailing comma
print("\n=== STEP 6: single-item tuple ===")
not_a_tuple = (5)
real_tuple = (5,)
print("(5)  ->", type(not_a_tuple))
print("(5,) ->", type(real_tuple))

# STEP 7: Methods and functions (read-only information only)
print("\n=== STEP 7: .count(), .index(), len() ===")
fibonacci_numbers = (1, 1, 2, 3, 5, 8, 13)
print("fibonacci_numbers        =", fibonacci_numbers)
print(".count(1)                ->", fibonacci_numbers.count(1))   # 2  (1 appears twice)
print(".index(5)                ->", fibonacci_numbers.index(5))   # 4  (5 is at position 4)
print("len(fibonacci_numbers)   ->", len(fibonacci_numbers))       # 7

# STEP 8: Tuple unpacking (nice real-world use of tuples)
print("\n=== STEP 8: unpacking ===")
latitude, longitude = jakarta_geolocation
print("latitude  =", latitude)
print("longitude =", longitude)
