# %% [markdown]
# # Object Oriented Programming in Python
# **Programming Fundamental - Module 7 - Student Practice File**
#
# How to use this file:
# - Run each section from top to bottom and read the output.
# - Change the values, run again, and see what happens.
# - Exercises are in Part 6. Fill in the `TODO` parts, then run the checks.
#
# Outline:
# 1. Introduction to OOP
# 2. Class and Object
# 3. `__init__` and `self`
# 4. Methods
# 5. Basic Inheritance
# 6. Exercises

# %% [markdown]
# ---
# # Part 1: Introduction to OOP
# - **Procedural**: data (variables) and functions are separated.
# - **OOP**: data and functions that belong together are grouped into one **object**.
# - In OOP, data = **attributes**, functions = **methods**.

# %% [markdown]
# ## 1.1 Procedural approach
# Data lives outside, and functions need `global` to change it.

# %%
name = "Alice"
email = "alice@mail.com"
age = 25

def update_email(new_email):
    global email
    email = new_email

def send_email(message):
    print(f"Sending '{message}' to {email}")

update_email("alice@newmail.com")
send_email("Hello!")
# Imagine 10,000 users: we would need 10,000 sets of variables. Hard to manage!

# %% [markdown]
# ## 1.2 OOP approach
# Everything about a user is grouped inside one `class User`.

# %%
class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

    def change_email(self, new_email):
        self.email = new_email

    def send_email(self, message):
        print(f"Sending '{message}' to {self.email}")


alice = User("Alice", "alice@mail.com", 25)
bob = User("Bob", "bob@mail.com", 30)

alice.change_email("alice@newmail.com")
alice.send_email("Hello!")
bob.send_email("Hi!")        # Bob's data is not affected by Alice's change

# %% [markdown]
# ## 1.3 Why OOP? Bank account example
# Without OOP, we must pass the balance into every function by hand.

# %%
account_balance_1 = 1000
account_balance_2 = 500

def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    return balance - amount

account_balance_1 = deposit(account_balance_1, 100)
account_balance_2 = withdraw(account_balance_2, 50)
print(account_balance_1, account_balance_2)

# %% [markdown]
# With OOP, each account remembers its own balance.

# %%
class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount


account_1 = Account(1000)
account_2 = Account(500)

account_1.deposit(100)       # no need to pass the balance around
account_2.withdraw(50)
print(account_1.balance, account_2.balance)

# %% [markdown]
# ---
# # Part 2: Class and Object
# - **Class** = blueprint (cetak biru).
# - **Object** = real thing made from the blueprint (also called an *instance*).
#
# Naming rule (PEP 8): class names use **PascalCase** (`Car`, `MachineLearningModel`).

# %% [markdown]
# ## 2.1 Define a class

# %%
class Car:
    # attributes (data)
    fuel_capacity = 50
    engine_type = "gasoline"
    color = "red"
    position = 0

    # methods (behaviors)
    def honk(self):
        print("Tin! Tin!")

    def move_forward(self):
        self.position += 1

    def brake(self):
        print("brake!")

# %% [markdown]
# ## 2.2 Create objects from the class
# Two objects from one blueprint, but different objects in memory.

# %%
car_john = Car()
car_emily = Car()

print(car_john is car_emily)     # False: two different objects
print(type(car_john))            # <class '__main__.Car'>
print(car_john.color, car_emily.color)

# %% [markdown]
# ## 2.3 Access attributes and methods with a dot (`.`)
# Changing one object does not change the other.

# %%
print("before:", car_john.position, car_emily.position)   # 0 0

car_john.honk()
car_john.move_forward()

print("after: ", car_john.position, car_emily.position)   # 1 0
# TRY: call car_emily.move_forward() twice. What is car_emily.position now?

# %% [markdown]
# ---
# # Part 3: `__init__` and `self`
# All cars above are `"red"`. How can each car start with different values?
# We use the special method `__init__` (the **constructor**).

# %% [markdown]
# ## 3.1 `__init__` : set the initial state
# `__init__` runs automatically at the moment an object is created.
#
# Note: inside the class we write `self.` before the attribute name,
# so the value is stored in the object (e.g. `self.type_name = type_name`).

# %%
class Car:
    def __init__(self, type_name, color):
        self.type_name = type_name
        self.color = color
        self.position = 0

    def move_forward(self):
        self.position += 1


car_john = Car("sedan", "red")
car_emily = Car("SUV", "yellow")

print(car_john.type_name, car_john.color)
print(car_emily.type_name, car_emily.color)

# %%
# __init__ with 4 parameters, like the slide
class Car:
    def __init__(self, type_name, fuel_capacity, engine_type, color):
        self.type_name = type_name
        self.fuel_capacity = fuel_capacity
        self.engine_type = engine_type
        self.color = color
        self.position = 0

    def honk(self):
        print("Tin! Tin!")

    def move_forward(self):
        self.position += 1

    def brake(self):
        print("brake!")


car_john = Car("sedan", 50, "gasoline", "red")
print(vars(car_john))     # vars() shows all attributes stored inside the object

# %% [markdown]
# ## 3.2 What is `self`?
# `self` is **the object that is calling the method right now**.
# - When `car_john` runs a method, `self.color` means `car_john.color`.
# - When `car_emily` runs it, `self.color` means `car_emily.color`.

# %%
class Car:
    def __init__(self, color):
        self.color = color

    def show_self(self):
        print("self is:", self, "| color:", self.color)


car_john = Car("red")
car_emily = Car("yellow")

print("car_john object:", car_john)
car_john.show_self()
print("car_emily object:", car_emily)
car_emily.show_self()
# Compare the memory addresses: self is the same object as car_john / car_emily.

# %% [markdown]
# ---
# # Part 4: Methods
# A method is a normal function written **inside a class**.
# - Always put `self` as the first parameter in the definition: `def move_forward(self, distance):`
# - Do **not** pass `self` when calling: `car_john.move_forward(10)`

# %% [markdown]
# ## 4.1 Adding behavior with methods

# %%
class Car:
    def __init__(self, type_name, color, fuel=0):    # fuel has a default value
        self.type_name = type_name
        self.color = color
        self.fuel = fuel
        self.position = 0

    def move_forward(self, distance):
        if self.fuel > 0:
            self.position += distance
            self.fuel -= 1
        else:
            print("No fuel!")


car_john = Car("sedan", "red", 40)     # fuel = 40
car_emily = Car("SUV", "yellow")       # fuel = 0 (default)

car_john.move_forward(10)
car_emily.move_forward(10)             # No fuel!

print("john :", car_john.position, car_john.fuel)     # 10 39
print("emily:", car_emily.position, car_emily.fuel)   # 0 0

# %% [markdown]
# ## 4.2 What happens behind the scenes?
# When we write `car_john.move_forward(10)`:
# 1. Python looks for `move_forward` in `class Car`.
# 2. It automatically passes `car_john` into `self`.
# 3. `10` goes into `distance`.
# 4. The code inside runs: `car_john.fuel` goes from 40 to 39.
# 5. Control returns to the line that called the method.
#
# These two lines do the same thing:

# %%
car_a = Car("sedan", "red", 40)
car_b = Car("sedan", "red", 40)

car_a.move_forward(10)             # normal way
Car.move_forward(car_b, 10)        # what Python really does: we pass the object ourselves

print(car_a.position, car_b.position)   # 10 10

# %%
# Common mistake: passing self manually when calling through the object
try:
    car_a.move_forward(car_a, 10)
except TypeError as error:
    print("TypeError:", error)

# %% [markdown]
# ---
# # Part 5: Basic Inheritance
# A **child class** can reuse everything from a **parent class**, and add its own things.
# Real example: in `scikit-learn` and `PyTorch`, models inherit from a base class.

# %% [markdown]
# ## 5.1 Parent class

# %%
class MachineLearningModel:
    def __init__(self, task, train_data, test_data):
        self.task = task
        self.train_data = train_data
        self.test_data = test_data

    def train(self):
        print(f"Training a {self.task} model with {len(self.train_data)} rows")

    def test(self):
        print(f"Testing a {self.task} model with {len(self.test_data)} rows")

# %% [markdown]
# ## 5.2 Child class with `super().__init__()`
# `class RegressionModel(MachineLearningModel):` means "RegressionModel inherits from MachineLearningModel".
#
# Note: write `super()` **with parentheses**: `super().__init__(...)`.

# %%
class RegressionModel(MachineLearningModel):
    def __init__(self, train_data, test_data):
        super().__init__(task="regression",
                         train_data=train_data,
                         test_data=test_data)
        self.error_function = "r2"          # attribute only for the child

    def multicollinearity_test(self):       # method only for the child
        print("Running multicollinearity test...")


model = RegressionModel(train_data=[1, 2, 3, 4], test_data=[5, 6])

model.train()                    # inherited from the parent
model.test()                     # inherited from the parent
print(model.error_function)      # own attribute
model.multicollinearity_test()   # own method

# %% [markdown]
# ## 5.3 Check the relationship
# `isinstance()` tells whether an object is made from a class (or its parent).

# %%
print(isinstance(model, RegressionModel))          # True
print(isinstance(model, MachineLearningModel))     # True  (a child is also a parent type)
print(issubclass(RegressionModel, MachineLearningModel))   # True

# %% [markdown]
# ## 5.4 Why inheritance?
# - **Code reuse**: no need to rewrite `train()` and `test()`.
# - **Easy to update**: fix a bug in the parent's `train()` and all children get the fix.

# %%
class ClassificationModel(MachineLearningModel):
    def __init__(self, train_data, test_data):
        super().__init__("classification", train_data, test_data)
        self.error_function = "accuracy"


clf = ClassificationModel([1, 2, 3], [4])
clf.train()          # same train() as RegressionModel, written only once

# %% [markdown]
# ---
# # Part 6: Exercises
# Fill in the `TODO` parts. Run the check cell below each exercise.
# Solutions are in `oop_python_solutions`.

# %%
# Small helpers used by the checks (no need to edit)
import io
from contextlib import redirect_stdout

def check(label, actual, expected):
    if actual == expected:
        print(f"PASS  {label} -> {actual!r}")
    else:
        print(f"FAIL  {label} -> got {actual!r}, expected {expected!r}")

def captured(func, *args):
    """Run func and return what it printed (without the trailing newline)."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        func(*args)
    return buffer.getvalue().strip()

# %% [markdown]
# ## Exercise 1: `BankAccount`
# Create `class BankAccount` with:
# - attributes `owner_name` and `balance` (set in `__init__`; `balance` default is `0`)
# - method `deposit(amount)`: add `amount` to the balance
# - method `withdraw(amount)`: if the balance is enough, subtract it;
#   otherwise print `"Insufficient balance."` and keep the balance unchanged
#
# Then create at least two different accounts and test both methods.

# %%
class BankAccount:
    # TODO: write your code here
    pass

# %%
try:
    acc1 = BankAccount("Alice", 1000)
    acc2 = BankAccount("Bob")

    check("owner_name", acc1.owner_name, "Alice")
    check("default balance", acc2.balance, 0)

    acc1.deposit(500)
    check("deposit", acc1.balance, 1500)

    acc1.withdraw(200)
    check("withdraw", acc1.balance, 1300)

    message = captured(acc2.withdraw, 100)
    check("insufficient message", message, "Insufficient balance.")
    check("balance unchanged", acc2.balance, 0)

    check("accounts are independent", (acc1.balance, acc2.balance), (1300, 0))
except Exception as error:
    print(f"FAIL  checks stopped -> {type(error).__name__}: {error}")
    print("      (finish the class above first, then run this cell again)")

# %% [markdown]
# ## Exercise 2 (extra): `SavingsAccount` inherits `BankAccount`
# Create `class SavingsAccount(BankAccount)`:
# - `__init__(self, owner_name, balance=0, interest_rate=0.05)` and call `super().__init__(...)`
# - new method `add_interest()`: deposit `balance * interest_rate` into the account
#
# It should still have `deposit()` and `withdraw()` from the parent.

# %%
class SavingsAccount(BankAccount):
    # TODO: write your code here
    pass

# %%
try:
    saving = SavingsAccount("Citra", 1000, 0.1)

    saving.add_interest()
    check("add_interest", saving.balance, 1100)

    saving.withdraw(100)
    check("inherited withdraw", saving.balance, 1000)

    check("isinstance parent", isinstance(saving, BankAccount), True)
    check("default interest", SavingsAccount("Dewi").interest_rate, 0.05)
except Exception as error:
    print(f"FAIL  checks stopped -> {type(error).__name__}: {error}")
    print("      (finish Exercise 1 and this class first, then run this cell again)")
