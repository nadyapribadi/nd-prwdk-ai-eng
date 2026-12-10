# %% [markdown]
# # Python Function and File Handling
# **Programming Fundamental - Student Practice File**
#
# How to use this file:
# - Run each section and read the output.
# - Change the values, run again, and see what happens.
# - Exercises are at the end (Part 5). Fill in the `TODO` parts, then run the checks.
#
# Outline:
# 1. Python Function
# 2. Namespace and Scope
# 3. Nested, Callback, and Recursive Function
# 4. Working with External Files
# 5. Exercises

# %% [markdown]
# ---
# # Part 1: Python Function
# A function is like a recipe: **inputs** (ingredients) -> **logic** (steps) -> **output** (result).

# %% [markdown]
# ## 1.1 Built-in functions
# Already available in Python, no `import` needed.

# %%
print("Hello")                  # print()
print(len([1, 2, 3, 4]))        # len()
print(list(range(5)))           # range()
print(type(10), abs(-7), max(3, 9, 5), sum([1, 2, 3]))  # more built-ins
# TRY: what other built-in functions have you used? (int, str, sorted, round ...)

# %% [markdown]
# ## 1.2 Function with `def`
# Python creates a *function object* and the name `greet` points to it.

# %%
def greet():
    print("Hello world!")

print(greet)   # prints the function object, it does NOT run the function

# %% [markdown]
# ## 1.3 Calling a function
# Use the name followed by `()`. Watch the order of the output.

# %%
def greet():
    print("Hello world!")

greet()                                   # 1. control jumps into the function
print("This is outside the function.")    # 3. control continues here

# %% [markdown]
# ## 1.4 Function with input (parameter vs argument)
# - **Parameter**: placeholder in the definition (`name`)
# - **Argument**: actual value passed when calling (`"Alice"`)

# %%
def greet(name):
    print("Hello", name + "!")

greet("Alice")
greet("Bob")
print("This is outside the function.")
# TRY: call greet() with no argument. What error do you get?

# %% [markdown]
# ## 1.5 Default parameter value

# %%
def greet(name="Bob", time=None):
    if time:
        print(f"Selamat {time}, {name}!")
    else:
        print(f"Halo, {name}!")

greet()                    # Halo, Bob!
greet("Andi")              # Halo, Andi!
greet(time="pagi")         # Selamat pagi, Bob!
greet("Andi", "pagi")      # Selamat pagi, Andi!

# %% [markdown]
# ## 1.6 `return` statement
# `print()` only shows a value. `return` sends it back so we can store/reuse it.

# %%
# Without return
def multiply_no_return(num1, num2):
    result = num1 * num2

x = multiply_no_return(5, 10)
print("Without return, x =", x)       # None

# %%
# With return
def multiply(num1, num2):
    result = num1 * num2
    return result

x = multiply(5, 10)
print("With return, x =", x)          # 50
print("Reuse it:", multiply(x, 2))    # 100

# %% [markdown]
# ## 1.7 Function with `lambda`
# A lambda is a function without a name, written in a single line:
# `lambda parameter(s): expression`

# %%
def single_line_function(num1, num2, num3):
    return (num1 + num2 + num3) / 3

lambda_function = lambda num1, num2, num3: (num1 + num2 + num3) / 3

print(single_line_function(1, 2, 3))   # 2.0
print(lambda_function(1, 2, 3))        # 2.0

# %%
# lambda is often used inside other functions like map()
numbers = [3, 1, 2]
print(list(map(lambda x: x * -2, numbers)))   # [-6, -2, -4]

# %% [markdown]
# ## 1.8 Writing a clean function
# Use: descriptive name, meaningful parameter names, type hints, and a docstring.

# %%
def calc(lst):                       # hard to understand
    lst.sort()
    if len(lst) % 2 != 0:
        return lst[len(lst) // 2]
    else:
        mid1 = len(lst) // 2 - 1
        mid2 = len(lst) // 2
        return (lst[mid1] + lst[mid2]) / 2


def get_median(data: list) -> float:  # clean version
    """
    Get the median value from a list of numbers.

    Args:
        data (list): A list of numbers.

    Returns:
        float: The median value.
    """
    data.sort()
    if len(data) % 2 != 0:
        return data[len(data) // 2]
    else:
        mid1 = len(data) // 2 - 1
        mid2 = len(data) // 2
        return (data[mid1] + data[mid2]) / 2


print(calc([5, 1, 3, 2]))        # 2.5
print(get_median([5, 1, 3, 2]))  # 2.5
print(get_median.__doc__)        # the docstring is available at runtime
help(get_median)

# %% [markdown]
# ---
# # Part 2: Namespace and Scope

# %% [markdown]
# ## 2.1 Namespace
# A namespace is a storage area where Python keeps track of names and the objects they refer to.
# Three levels: **Built-in** -> **Global (module)** -> **Local (function)**.

# %%
name = "Alice"
age = 25

def greet():
    print("Hi!")

# Global namespace: names created in our program
user_names = [n for n in globals() if not n.startswith("_")]
print("Some global names:", user_names[-6:])

# Built-in namespace: names provided by Python
import builtins
print("print" in dir(builtins), "range" in dir(builtins), "input" in dir(builtins))

# %%
# Local namespace: names created inside a function
def show_local():
    message = "Halo!"
    local_x = 10
    print("Local names inside function:", list(locals().keys()))

show_local()

# %% [markdown]
# ## 2.2 Scope: global vs local variable
# - Global variable: created outside a function, can be read inside it.
# - Local variable: created inside a function, only accessible there.

# %%
name = "Alice"          # global

def greet():
    message = "Halo!"   # local
    print(message)
    print(name)         # reading a global is OK

greet()

try:
    print(message)      # message only exists inside greet()
except NameError as error:
    print("NameError:", error)

# %% [markdown]
# ## 2.3 The `global` keyword
# Use `global` to **modify** a global variable from inside a function.

# %%
position = 0

def move_forward():
    global position      # use position from the global scope
    position += 1
    print("Moved forward")

def if_move_forward():
    next_position = position + 1    # only reading, no global needed
    print(f"Position if moved: {next_position}")

print(position)         # 0
if_move_forward()       # Position if moved: 1
print(position)         # 0
move_forward()          # Moved forward
print(position)         # 1

# %%
# Without `global`, modifying a global variable gives UnboundLocalError
position = 0

def move_forward_broken():
    position += 1       # Python thinks `position` is local here
    print("Moved forward")

try:
    move_forward_broken()
except UnboundLocalError as error:
    print("UnboundLocalError:", error)
# TRY: add `global position` as the first line of move_forward_broken() and run again.

# %% [markdown]
# ---
# # Part 3: Nested, Callback, and Recursive Function

# %% [markdown]
# ## 3.1 Nested function
# `add_tax` only exists while `calculate_total` is running.

# %%
def calculate_total(prices):
    tax_rate = 0.11

    def add_tax(price):
        return price * (1 + tax_rate)

    total = 0
    for price in prices:
        total += add_tax(price)
    return total

print(calculate_total([10000, 20000]))   # 33300.0 (approx)

try:
    add_tax(100)         # not accessible from outside
except NameError as error:
    print("NameError:", error)

# %% [markdown]
# ## 3.2 Callback function
# A function passed as an argument to another function.

# %%
def tambah(a, b):
    return a + b

def kurang(a, b):
    if a >= b:
        return a - b
    else:
        return b - a

def kalkulator(operasi, a, b):
    return operasi(a, b)      # operasi is a callback function

print(kalkulator(tambah, 1, 3))   # 4
print(kalkulator(kurang, 1, 2))   # 1
print(kalkulator(kurang, 5, 2))   # 3
print(kalkulator(lambda a, b: a * b, 4, 5))  # lambda as callback -> 20

# %% [markdown]
# ## 3.3 Recursive function
# A function that calls itself until it reaches a stopping condition.

# %%
def countdown(num):
    print(num)
    if num > 1:              # stopping condition: when num is 1, stop
        countdown(num - 1)

countdown(3)

# %%
# Another recursive example: factorial   5! = 5 * 4 * 3 * 2 * 1
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))   # 120
# TRY: what happens if you remove the stopping condition? (RecursionError)

# %% [markdown]
# ---
# # Part 4: Working with External Files
# Files let programs store and retrieve data permanently.
#
# | Mode | Meaning | Explanation |
# |------|---------|-------------|
# | `"r"` | Read | File must exist |
# | `"w"` | Write | Deletes old content; creates the file if missing |
# | `"a"` | Append | Adds to the end; creates the file if missing |
#
# The files created here are saved in the same folder where you run this script/notebook.

# %% [markdown]
# ## 4.1 Writing a file

# %%
file = open("data.txt", "w")
file.write("Hello, Python!")
file.close()                      # always close the file
print("data.txt written")

# %% [markdown]
# ## 4.2 Reading a file

# %%
file = open("data.txt", "r")
content = file.read()
print(content)
file.close()

# %% [markdown]
# ## 4.3 Append vs write
# Compare what `"a"` and `"w"` do to existing content.

# %%
file = open("data.txt", "a")
file.write("\nWelcome!")           # \n = new line
file.close()

file = open("data.txt", "r")
print("After append:\n" + file.read())
file.close()

file = open("data.txt", "w")      # "w" erases the old content!
file.write("Only this remains.")
file.close()

file = open("data.txt", "r")
print("\nAfter write:\n" + file.read())
file.close()

# %% [markdown]
# ## 4.4 The `with` statement
# `with` closes the file for us automatically.
#
# Note: write `as file` to get the file object.

# %%
with open("data.txt", "w") as file:
    file.write("Hello!\nWelcome!")

with open("data.txt", "r") as file:
    content = file.read()

print(content)

# %%
# Other ways to read
with open("data.txt", "r") as file:
    for line in file:                 # read line by line
        print("line:", line.strip())

with open("data.txt", "r") as file:
    lines = file.readlines()          # list of lines
print(lines)

# %%
# "r" needs the file to exist
try:
    with open("file_does_not_exist.txt", "r") as file:
        print(file.read())
except FileNotFoundError as error:
    print("FileNotFoundError:", error)

# %% [markdown]
# ---
# # Part 5: Exercises
# Fill in the `TODO` parts. Run the check cell below each exercise.
# Solutions are in `python_function_file_handling_solutions`.

# %%
# Small helper used by the checks (no need to edit)
def check(label, actual, expected):
    # numbers are compared with a small tolerance (0.001) because of rounding
    if isinstance(expected, float) and isinstance(actual, (int, float)):
        same = abs(actual - expected) <= 0.001
    else:
        same = actual == expected
    if same:
        print(f"PASS  {label} -> {actual!r}")
    else:
        print(f"FAIL  {label} -> got {actual!r}, expected {expected!r}")

# %% [markdown]
# ## Exercise 1: `get_circle_area`
# Two parameters, `radius` and `diameter`, both default `None`.
# Return the area of the circle (rounded to 3 decimals). If both are given, use `radius`.
#
# - `get_circle_area(radius=7)` -> 153.938
# - `get_circle_area(diameter=7)` -> 38.484
#
# Hint: area = pi * r ** 2, and r = diameter / 2. Use `import math` -> `math.pi`.
# Note: with `math.pi` the diameter=7 result is 38.485 (the slide shows 38.484 because it uses pi = 3.14159).
# Both are accepted by the check (tolerance 0.001).

# %%
import math

def get_circle_area(radius=None, diameter=None):
    # TODO: write your code here
    pass

# %%
check("radius=7", get_circle_area(radius=7), 153.938)
check("diameter=7", get_circle_area(diameter=7), 38.484)
check("both given -> use radius", get_circle_area(radius=7, diameter=100), 153.938)

# %% [markdown]
# ## Exercise 2: `convert_temperature`
# Parameters: a temperature and a unit (`"C"` or `"F"`).
# - `"C"`: convert Celsius to Fahrenheit
# - `"F"`: convert Fahrenheit to Celsius
#
# - `convert_temperature(20, "C")` -> 68
# - `convert_temperature(68, "F")` -> 20

# %%
def convert_temperature(temperature, unit):
    # TODO: write your code here
    pass

# %%
check("20 C -> F", convert_temperature(20, "C"), 68)
check("68 F -> C", convert_temperature(68, "F"), 20)
check("0 C -> F", convert_temperature(0, "C"), 32)

# %% [markdown]
# ## Exercise 3: `analyze_number`
# Take an integer and return one message that combines:
# 1. positive / negative / zero
# 2. even / odd
# 3. prime or not (only for positive numbers)
#
# - `analyze_number(7)` -> `"Prime and odd"`
# - `analyze_number(-2)` -> `"Negative and even"`
# - `analyze_number(9)` -> `"Positive and odd"`
# - `analyze_number(0)` -> `"Zero"`
#
# Hint: write a small helper `is_prime(n)`. Remember 1 is not prime.

# %%
def analyze_number(number):
    # TODO: write your code here
    pass

# %%
check("7", analyze_number(7), "Prime and odd")
check("-2", analyze_number(-2), "Negative and even")
check("9", analyze_number(9), "Positive and odd")
check("0", analyze_number(0), "Zero")
check("2", analyze_number(2), "Prime and even")
check("4", analyze_number(4), "Positive and even")

# %% [markdown]
# ## Exercise 4: Invoice (file writing)
# Ask the user for the **item name, price, and quantity** of each fruit,
# then save to `invoice.txt` in this format (total = price * qty):
#
# ```
# nama buah = "mangga"
# qty = 2
# total = 10,000
# -
# nama buah = "apel"
# qty = 3
# total = 9,000
# -
# ```
# Then print: `Invoice saved to "invoice.txt"`
#
# Tip: let the user type `done` as the item name to stop. Use `f"{total:,}"` for the comma format.

# %%
def create_invoice(filename="invoice.txt"):
    # TODO: ask input() in a loop, then write to the file with "with open(...)"
    pass

# Run it by yourself (it will ask for input):
# create_invoice()

# %% [markdown]
# ## Exercise 5: `get_total` (file reading)
# Write `get_total(list_of_price, discount)` that returns the total after discount
# (`discount` in percent). Then read the prices from `invoice.txt` and use them as input.
#
# Expected output:
# ```
# Reading from "invoice.txt"
# Harga terbaca [10000, 9000]
# Diskon 10%
# Harga akhir = 17100
# ```
# Hint: lines that start with `total` hold the price. Remove the comma, convert to `int`.

# %%
def get_total(list_of_price, discount):
    # TODO: write your code here
    pass


def read_prices(filename="invoice.txt"):
    # TODO: read the file and return a list of ints, e.g. [10000, 9000]
    pass

# %%
# Check without typing input: we create a sample invoice file first
with open("invoice_sample.txt", "w") as f:
    f.write('nama buah = "mangga"\nqty = 2\ntotal = 10,000\n-\n')
    f.write('nama buah = "apel"\nqty = 3\ntotal = 9,000\n-\n')

check("get_total", get_total([10000, 9000], 10), 17100)
check("read_prices", read_prices("invoice_sample.txt"), [10000, 9000])

# %%
# Full flow with your own invoice.txt (run create_invoice() first)
# prices = read_prices("invoice.txt")
# print('Reading from "invoice.txt"')
# print("Harga terbaca", prices)
# print("Diskon 10%")
# print("Harga akhir =", int(get_total(prices, 10)))
