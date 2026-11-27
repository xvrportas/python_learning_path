# Python Learning Workbook & Concept Reference

Welcome to your central Python learning reference. This document breaks down core Python concepts, syntax rules, and practical mental models from scratch.

## Table of Contents

**Part 0 — Orientation**

- 0. The Python Hierarchy: From SDK to a Single Line of Code

**Part 1 — Language Basics**

- 1. Core Python Foundations (Objects, Dot Notation & Syntax)
- 2. Control Flow & Error Handling (`if / elif` and `try / except`)
- 3. Truthiness vs. the Boolean Value `True`

**Part 2 — Functions**

- 4. Functions, Parameter Rules & Methods
- 5. Lambda Functions & Functional Built-ins

**Part 3 — Text & Numbers**

- 6. String Formatting & F-Strings (`f'...'`)
- 7. Floats vs. Decimals

**Part 4 — Data Structures & Comprehensions**

- 8. Core Python Built-in Data Structures
- 9. Comprehensions (List, Dict, and Set)
- 10. Dictionaries: Nested Data, Adding, Updating & Deleting
- 11. Counting: `len()`, `.count()`, Tallies & `collections`
- 12. When to Use Quotes Inside Square Brackets

**Part 5 — Iteration & Laziness**

- 13. The Iteration Protocol: Iterables, Iterators, `iter()` & `next()`
- 14. Generators: Producing Values on Demand

**Part 6 — Files & Pandas**

- 15. Reading Files: `with`, `.readline()` & Generators
- 16. Pandas DataFrames vs. Python Lists
- 17. Memory-Efficient Stream & Chunk Processing

**Part 7 — Classes, Context Managers & Decorators**

- 18. Classes, `self` & Properties
- 19. Dataclasses & `namedtuple`
- 20. Context Managers: Guaranteed Setup and Cleanup
- 21. Decorators: Wrapping Functions with Extra Behaviour

---

# Part 0 — Orientation

## 0. The Python Hierarchy: From SDK to a Single Line of Code

Before writing code, it helps to understand how Python organizes files from the entire platform down to a single script.

### 0.1 The Mental Model: From Workshop to Tool

```text
📦 SDK (Software Development Kit)  ──► The entire workshop (tools + platform + manual)
 └── 📁 Package / Library          ──► The toolbox / folder containing related tools
      └── 📄 Module (.py file)     ──► A single tool (one Python file)
           └── ⚙️ Functions/Classes ──► The moving parts inside the tool
```

### 0.2 How It Looks on Your Computer (The File Tree)

```text
📦 my_cloud_sdk/                 <-- [SDK]: The whole kit (APIs, documentation, CLI tools, libraries)
 │
 └── 📁 analytics/               <-- [Package / Library]: A folder bundling related modules
      │── 📄 __init__.py         <-- Special file telling Python: "This folder is an importable package"
      │
      ├── 📄 data_cleaner.py     <-- [Module]: A single Python file (.py)
      │    ├── def remove_nulls():   <-- Function: Reusable action
      │    └── class Formatter:      <-- Class: Blueprint for data objects
      │
      └── 📄 reports.py          <-- [Module]: Another single Python file (.py)
```

### 0.3 Quick Definitions

* **SDK (Software Development Kit):** The full developer kit provided by a platform (like Google Cloud, AWS, or Stripe) to build software for their systems. It includes packages, command-line tools (CLIs), documentation, sample code, and authentication tools.
* **Library / Package:** A collection of Python modules bundled in a folder. When you run `pip install ...`, you are downloading and installing a library/package.
* **Module:** Literally **a single `.py` file**. Any Python file you write (like `exe_4.py` or `set_up.py`) is technically a module that can be imported by other files using `import file_name`.
* **Script / Program:** A module intended to be executed directly from your terminal (`python my_script.py`).

---

# Part 1 — Language Basics

## 1. Core Python Foundations (Objects, Dot Notation & Syntax)

### 1.1 The "Object" Mental Model: The Smart Box

In Python, **everything is an object** (numbers, text strings, lists, dictionaries, and even functions). An object is an entity in memory that holds both data (state/attributes) and behavior (methods). Every object possesses an identity (memory address), a type, and a value.

* **The Smart Box Analogy:** Think of any object as a self-contained box living in your computer's memory.
  * **Data inside the box (Attributes):** What the object *knows* about itself (e.g., a person's `name` or `age`, or a string's characters).
  * **Buttons outside the box (Methods):** What the object *knows how to do* (e.g., a string's `.upper()` or a list's `.append()`).

### 1.2 The Dot Notation (`.`): Your "Access Key"

Whenever you see a period `.` in Python, you are reaching into an object:

* `car.color` → Looking at data inside the box (**Attribute** — no parentheses).
* `car.drive()` → Pushing a button to run an action (**Method** — needs parentheses `()`).

### 1.3 Python Syntax Decoded (The Symbols Demystified)

| Symbol | Name                      | Plain English Meaning                                               | Example                              |
| :----- | :------------------------ | :------------------------------------------------------------------ | :----------------------------------- |
| `:`  | **Colon**           | *"Here comes an indented block of instructions!"*                 | `def greet():`, `if score > 50:` |
|        | **4 Spaces**        | *"This code belongs inside the block above."*                     | Lines inside functions or loops.     |
| `()` | **Parentheses**     | *"Execute / Call an action"* or group an immutable `tuple`.     | `print("hello")`, `(10, 20)`     |
| `[]` | **Square Brackets** | *"Create a list"* or *"Access an item at this index position"*. | `[1, 2, 3]`, `fruits[0]`         |
| `{}` | **Curly Braces**    | *"Create a key-value dictionary"* or a unique `set`.            | `{"name": "Alice"}`, `{1, 2}`    |
| `=`  | **Single Equals**   | *"Assign / Store: point this label to this object."*              | `age = 25`                         |
| `==` | **Double Equals**   | *"Question: Are these two values equal?"* (True/False).           | `if age == 25:`                    |

### 1.4 Essential Vocabulary

* **Object:** A discrete entity in memory that holds both data (state/attributes) and behavior (methods). Every object possesses an identity (memory address), a type, and a value.
* **Class:** A user-defined prototype or blueprint from which objects are created. A class encapsulates data (attributes) and operations (methods) that manipulate that data.
* **Instance:** A concrete object instantiated from a class (e.g., `"hello"` is an instance of the `str` class; `[1, 2]` is an instance of `list`).
* **Variable:** A symbolic name or label that points to an object in memory. Variables in Python do not strictly *store* data; they serve as references to the memory address where the object lives.
* **Function:** A reusable, standalone block of organized code designed to perform a single, related action. In Python, functions are *first-class citizens*, meaning they are objects themselves and can be assigned to variables, passed into other functions as arguments, or returned from other functions.
* **Method:** A function defined inside a class that is explicitly associated with an instance (or the class itself) and typically accesses internal state via `self`.
* **Iterable:** Any Python object capable of returning its members one at a time, permitting it to be traversed in a `for` loop. Common built-in iterables include lists, tuples, strings, dictionaries, and sets.
* **Iterator:** An object representing a continuous stream of data. It is returned when you pass an iterable into the `iter()` function and produces the next value when passed to `next()`.
* **Docstring:** A multi-line string literal (`"""..."""`) occurring as the very first statement in a module, function, class, or method definition, used specifically to document the object's purpose and expected inputs/outputs.

---

## 2. Control Flow & Error Handling (`if / elif` and `try / except`)

### 2.1 Control Flow: `elif` vs. Multiple `if` Statements

| Pattern                                    | Flow Logic                                                                           | When to use                                    |
| :----------------------------------------- | :----------------------------------------------------------------------------------- | :--------------------------------------------- |
| **`if` ... `elif` ... `else`** | **Mutually Exclusive:** Halts evaluation at the very first `True` condition. | Categorization, tiers, grading.                |
| **`if` ... `if` ... `if`**     | **Independent Checks:** Every condition is evaluated unconditionally.          | Validation, additive flags, multi-rule checks. |

```python
score = 85

# 1. Mutually Exclusive (Correct for Tiers):
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"  # Executes this and exits the entire chain!
elif score >= 70:
    grade = "C"

# 2. Independent Checks (Correct for Additive Features):
tags = []
if score > 50:
    tags.append("passing")
if score > 80:
    tags.append("honor_roll")  # Both checks run independently!
```

### 2.2 Core Anatomy of Error Handling

Python processes exceptions using a four-block structure: `try`, `except`, `else`, and `finally`.

```text
┌──────────────┐
│     try      │ ──► Code that might fail
└──────┬───────┘
       │
       ├─► [Error Occurs] ──► except ──► Code to handle specific failure
       │
       ├─► [No Errors]    ──► else   ──► Code to run only if try succeeds
       │
       ▼
┌──────────────┐
│   finally    │ ──► Runs ALWAYS (cleanup, close connections, etc.)
└──────────────┘
```

### 2.3 Catching Specific Exceptions

```python
raw_input = "forty"

try:
    # Attempt conversion
    converted = int(raw_input)
    print(f"Parsed value: {converted}")
except ValueError:
    # Triggered if conversion fails
    print("Handled: Input could not be parsed to an integer.")
```

### 2.4 Practical Transaction Flow Example

```python
def process_client_charge(charge_amount):
    try:
        charge = float(charge_amount)
        fee = charge * 0.05
        net = charge - fee
    except (ValueError, TypeError) as err:
        print(f"Failed transaction processing: {err}")
        return None
    else:
        # Runs ONLY if conversion and calculation succeeded without errors
        print(f"Transaction verified. Net total: ${net:.2f}")
        return net
    finally:
        # Always executes (useful for logging, session cleanup, database disconnects)
        print("Audit logged: Charge transaction attempt finished.\n")

# Succeeded call: runs try -> else -> finally
process_client_charge(100)

# Failed call: runs try -> except -> finally
process_client_charge("invalid_price")
```

---

## 3. Truthiness vs. the Boolean Value `True`

### 3.1 Truthiness in an `if` Statement

Python allows many values to be used as conditions. A condition does not have to contain the literal Boolean `True` or `False`; Python evaluates whether the value is truthy or falsy.

```python
sex = "FEMALE"

if sex:
    print("The condition passed")
```

Output:

```text
The condition passed
```

A non-empty string is truthy. Other examples of truthy values include non-zero numbers and non-empty lists. Common falsy values include `False`, `None`, numeric zero, an empty string, an empty list, and an empty dictionary.

### 3.2 `value is True` Is a Stricter Check

The identity operator `is` checks whether two references point to the same object. In this exercise, `value is True` checks whether the value is the actual Boolean object `True`.

```python
sex = "FEMALE"
tracked = True

print(bool(sex))       # True
print(sex is True)     # False

print(bool(tracked))   # True
print(tracked is True) # True
```

Output:

```text
True
False
True
True
```

The string `"FEMALE"` is truthy because it is non-empty, but it is not the Boolean object `True`. The value `tracked` is the Boolean `True`, so both checks are true.

### 3.3 Why the Penguin Exercise Prints Those Results

The exercise effectively performs two checks for each key:

```python
if penguin_305_details["sex"]:
    sex_is_true = penguin_305_details["sex"] is True
    print(f"{penguin_305_details['sex']}: {sex_is_true}")
```

If the stored sex value is `"FEMALE"`:
1. `if "FEMALE":` passes because a non-empty string is truthy.
2. `"FEMALE" is True` evaluates to False because a string is not the Boolean object True.
3. The output is `FEMALE: False`.

For a stored Boolean value `True` under the `"tracked"` key:
1. `if True:` passes.
2. `True is True` evaluates to True.
3. The output is `True: True`.

**Important:** `FEMALE: False` does not mean the sex value itself is false. It means the string `"FEMALE"` is not literally the Boolean `True`.

### 3.4 Comparison Operators vs. Identity

- `==` checks whether values are equal.
- `is` checks whether two references identify the same object.
- `if value:` checks the truthiness of a value.

For Boolean identity checks, `value is True` is explicit. In ordinary conditional code, `if value:` is usually the natural way to test whether a value is truthy.

| Expression | What it asks |
| :--- | :--- |
| `if value:` | Is this value truthy? |
| `value == True` | Is this value equal to True? |
| `value is True` | Is this the actual Boolean True object? |

**Mental model:** Truthiness is about whether a value behaves as true in a condition. `is True` is about whether the value is specifically the Boolean object `True`. Those are not the same test.

---

# Part 2 — Functions

## 4. Functions, Parameter Rules & Methods

### 4.1 Function Anatomy at a Glance

```text
def   calculate_discount ( price , discount_percent=15 , round_result=True ) :
 │            │              │             │                     │           │
keyword  function_name   mandatory   optional param        optional param   announcement
                            param      with default          with default       colon
```

### 4.2 Default Arguments & The "Defaults at the End" Rule

When defining a function, parameters without default values must precede parameters that declare default values.

```python
def calculate_discount(price, discount_percent=15, round_result=True):
    """
    Calculates a discounted price with optional rounding.

    Parameters:
        price (float/int): Base price (mandatory).
        discount_percent (float/int): Percentage deduction (defaults to 15).
        round_result (bool): Round output to 2 decimal places (defaults to True).
    """
    discounted_price = price - (price * (discount_percent / 100))

    if round_result:
        return round(discounted_price, 2)
    else:
        return discounted_price
```

### 4.3 Invocation Patterns (Keyword vs. Positional)

Calling a function with keyword arguments (`key=value`) allows selective overriding without altering the underlying function defaults.

```python
original_price = 120.555

# Case 1: Rely entirely on default arguments (15% discount, rounded to 2 decimals)
price_default = calculate_discount(price=original_price)
print(f"Default (15%, rounded): {price_default}")

# Case 2: Override only round_result, leaving discount_percent at 15
price_unrounded = calculate_discount(price=original_price, round_result=False)
print(f"Unrounded: {price_unrounded}")

# Case 3: Override discount_percent and round_result explicitly
final_price = calculate_discount(
    price=original_price,
    discount_percent=25,
    round_result=False
)
print(f"Custom (25%, unrounded): {final_price}")

# Case 4: Reordering arguments using explicit keywords
price_reordered = calculate_discount(
    round_result=True,
    discount_percent=30,
    price=original_price
)
print(f"Reordered arguments: {price_reordered}")
```

### 4.4 Arbitrary Arguments: `*args` and `**kwargs`

Used when the exact number of incoming positional or keyword arguments is not known in advance.

| Construct    | Collected As | Purpose                                             | Example Call                                 |
| :----------- | :----------- | :-------------------------------------------------- | :------------------------------------------- |
| `*args`    | `tuple`    | Captures variable number of positional arguments    | `concat("Python", "is", "great!")`         |
| `**kwargs` | `dict`     | Captures variable number of named/keyword arguments | `build_profile(role="Admin", active=True)` |

#### Arbitrary Positional Arguments (`*args`)

An asterisk prefix bundles excess positional arguments into a single `tuple`:

```python
def concat(*args):
    """Concatenates multiple string arguments with spaces between them."""
    result = ""
    for arg in args:
        result += " " + arg
    return result.strip()

print(concat("Python", "is", "great!"))
# Output: Python is great!
```

#### Arbitrary Keyword Arguments (`**kwargs`)

A double asterisk prefix bundles excess keyword arguments into a single `dict`:

```python
def log_user_session(username, **kwargs):
    """Logs a user session along with any optional metadata passed."""
    print(f"Session for {username}:")
    for key, value in kwargs.items():
        print(f"  - {key}: {value}")

log_user_session("alice", role="Admin", ip="192.168.1.1", status="active")
# Output:
# Session for alice:
#   - role: Admin
#   - ip: 192.168.1.1
#   - status: active
```

### 4.5 The Bare Asterisk (`*`) as a Keyword-Only Boundary (The "Fence")

When `*` appears on its own without a parameter name in a function or method signature, it acts as a **strict boundary**:

* Parameters to the **left** of `*` may be passed positionally or by keyword.
* Parameters to the **right** of `*` **must** be passed as an explicit keyword argument (`name=value`).
* It does **not** collect excess positional arguments (passing extra positional arguments raises a `TypeError`).

```python
def configure_server(host, port=8080, *, secure=False, max_retries=3):
    return f"{host}:{port} (secure={secure}, retries={max_retries})"

# Valid calls:
configure_server("localhost")
configure_server("localhost", 9000, secure=True)

# TypeError: Attempting to pass 'secure' positionally:
# configure_server("localhost", 9000, True)
# Raises: TypeError: configure_server() takes from 1 to 2 positional arguments but 3 were given
```

> **Why use a bare `*`?** It prevents "boolean blindness" and signature ambiguity (e.g., calling `transfer_funds("acc1", "acc2", 100, True, False)` is unreadable compared to requiring `notify=True, dry_run=False`).

### 4.6 Parameter Ordering Hierarchy

When combining different argument types in a function definition, Python strictly requires this left-to-right order:

1. **Standard Positional** parameters
2. **Default / Optional** parameters
3. **`*args`** (arbitrary positional)
4. **Keyword-Only** parameters (parameters placed after `*args` or bare `*`)
5. **`**kwargs`** (arbitrary keyword)

```python
def complex_signature(mandatory, default=10, *args, kw_only=True, **kwargs):
    pass
```

### 4.7 Collection Unpacking (`*` and `**`)

Using asterisks during a function call unpacks existing iterables directly into arguments:

* `*list_or_tuple`: Unpacks items into separate positional arguments.
* `**dict`: Unpacks key-value pairs into separate keyword arguments.

```python
pricing_data = [150.0, 20]
display_options = {"round_result": True}

# Unpacks to: calculate_discount(150.0, 20, round_result=True)
discounted = calculate_discount(*pricing_data, **display_options)
```

### 4.8 Function vs. Method Mechanics

* **Function:** A standalone executable block defined independently via `def` or `lambda`. It lives in global or local scope and is invoked directly by its identifier: `len(data)`, `sum(values)`.
* **Method:** A function defined inside a class definition that is explicitly bound to an instance of that class. It accesses internal object state (via `self`) and must be invoked using dot notation: `object.method()`.

```python
# Standalone Function (receives object as argument)
lengths = len([1, 2, 3])

# Method (bound to the list instance)
numbers = [1, 2, 3]
numbers.append(4)  # Modifies numbers in place
```

### 4.9 Functions Are Objects (Pass Them Around Like Values)

**Plain English:** A function's name is just a label stuck on a function object, like a name tag on a box. You can give the box a second name tag, put it in a list or dictionary, or hand it to another function, all **without opening it** (without running it).

```python
def shout(text):
    return text.upper() + "!"

yell = shout            # A second name tag on the same function (no parentheses!)
print(yell("hello"))    # HELLO!

print(shout)            # <function shout at 0x...>  (the function object itself)
print(shout("hi"))      # HI!                        (the result of calling it)
```

The single most important syntax detail:

| You write | What it means |
| :--- | :--- |
| `shout` | The function object itself. Nothing runs. |
| `shout("hi")` | **Call** the function: its code runs and returns a value. |

Because functions are objects, you can store them in a dictionary and pick one at runtime:

```python
def jump():
    return "Player jumps"

def duck():
    return "Player ducks"

controls = {"w": jump, "s": duck}   # The values are function objects
key = "w"
print(controls[key]())              # Player jumps
```

`controls[key]` looks up the function; the final `()` calls it.

You can also pass a function **into** another function. You have already done this with built-ins:

```python
words = ["banana", "fig", "apple"]
print(sorted(words, key=len))   # ['fig', 'apple', 'banana']
```

`key=len` hands over the `len` function itself (no parentheses), and `sorted()` calls it on each word to decide the order. Passing a `lambda` (Chapter 5) works the same way.

### 4.10 Nested Functions, Closures & `nonlocal`

#### Nested Functions: A Helper That Lives in One Room

A function can be defined **inside** another function. The inner function only exists inside the outer one, like a helper who only works in one room.

```python
def print_receipt(items):
    def format_line(name, price):            # Inner helper function
        return f"{name:<10}{price:>6.2f}"

    for name, price in items:
        print(format_line(name, price))

print_receipt([("Coffee", 1.5), ("Cake", 3.25)])
# format_line("Tea", 2)   # NameError: format_line only exists inside print_receipt
```

#### Closures: A Function with a Backpack

When an outer function **returns** its inner function, the inner function carries a "backpack" holding the outer variables it uses, even after the outer function has finished running. That remembering function is called a **closure**.

```python
def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"   # Uses greeting from the outer function
    return greet                         # Return the function itself, NOT greet()

say_hello = make_greeter("Hello")
say_hola = make_greeter("Hola")

print(say_hello("Ana"))   # Hello, Ana!
print(say_hola("Ana"))    # Hola, Ana!
```

Step by step:

1. `make_greeter("Hello")` runs, creates `greet`, and returns it. `make_greeter` is now finished.
2. Yet `say_hello` still remembers `greeting = "Hello"`. That remembered variable lives in the closure's backpack.
3. Each call to `make_greeter` packs a **separate** backpack, so `say_hola` remembers `"Hola"`.

| You write | You get back |
| :--- | :--- |
| `return greet` | The inner function (a closure) to call later |
| `return greet()` | The inner function's **result**, calculated immediately |

#### `nonlocal`: Changing a Variable in the Backpack

Reading an outer variable works automatically. **Assigning** to it does not, because Python assumes any variable you assign inside a function is a brand-new local variable. `nonlocal` tells Python to use the enclosing function's variable instead.

```python
def make_scorekeeper():
    score = 0
    def add_points(points):
        nonlocal score          # "Use the outer score; don't create a new one"
        score += points
        return score
    return add_points

keep_score = make_scorekeeper()
print(keep_score(10))   # 10
print(keep_score(5))    # 15
```

Without `nonlocal score`, the line `score += points` raises `UnboundLocalError`: Python treats `score` as a new local variable and then tries to read it before it has a value.

| Inside a function you write | Python uses |
| :--- | :--- |
| `x = ...` (no keyword) | A new **local** variable |
| `nonlocal x` then `x = ...` | `x` from the **enclosing** function |
| `global x` then `x = ...` | `x` at the module (file) level; use rarely |

When Python looks up a name, it searches in the order **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in (the "LEGB" rule).

**Mental model:** Functions are values. Inner functions can be returned. A returned inner function keeps a backpack of the outer variables it uses. This is exactly the machinery that decorators are built on (Chapter 21).


---

## 5. Lambda Functions & Functional Built-ins

### 5.1 Lambda Functions (Anonymous Functions)

A `lambda` function is a small, throwaway function defined inline. It allows you to create a function quickly without the overhead of naming and declaring a full `def` block.

* **Syntax:** `lambda parameter1, parameter2: expression`
* **Implicit Return:** The function automatically returns whatever the single expression evaluates to, completely omitting the `return` keyword.
* **Limitations:** A lambda can only evaluate a single expression. You cannot use them for logic that requires multiple statements, loops, assignments (`=`), or complex `try`/`except` blocks.

### 5.2 Core Functional Built-ins (`map` and `filter`)

These built-in functions allow you to apply logic across entire lists or collections without writing explicit `for` loops.

* **`map(func, iterable)`:** Applies a function to every item in the provided iterable. Because `map()` returns a lazy iterator (`<map object>`), you must wrap it in a constructor like `list()` to evaluate and store the actual results.
* **`filter(func, iterable)`:** Evaluates each element against a function and keeps only the elements where the function evaluates to `True`.

**Example: Data Transformation Pipeline**

```python
salaries = [3200, 4500, 2800, 5100]

# Filter: Keep only salaries above 3000
high_earners = list(filter(lambda s: s > 3000, salaries))
# Output: [3200, 4500, 5100]

# Map: Apply a 20% tax deduction inline
net_salaries = list(map(lambda s: s * 0.8, high_earners))

invoices = [
    {"client": "TechCorp", "amount": 4200},
    {"client": "BioLabs", "amount": 1800}
]

# Sorts the dictionaries ascending by the "amount" key
sorted_invoices = sorted(invoices, key=lambda inv: inv["amount"])
```

---

# Part 3 — Text & Numbers

## 6. String Formatting & F-Strings (`f'...'`)

### 6.1 What Does `f'...'` (or `f"..."`) Mean?

The `f` prefix designates a **Formatted String Literal** (commonly known as an **f-string**, introduced in Python 3.6).

It instructs Python to treat any expression wrapped in curly braces `{...}` as live Python code, evaluating it dynamically at runtime and interpolating the result directly into the string.

```python
name = "Alice"
role = "Admin"

# Old style concatenation:
greeting_old = "Hello " + name + ", role: " + role

# F-string (idiomatic & fast):
greeting = f"Hello {name}, role: {role}"
```

### 6.2 Dynamic Expressions Inside `{}`

Anything that produces a value can run inside `{}`:

```python
price = 49.99
quantity = 3

# Arithmetic expressions:
print(f"Total: ${price * quantity}")

# Method calls:
user = "bruce wayne"
print(f"Welcome, {user.title()}!")

# Dictionary lookups (use different quote styles):
player = {"name": "Clark", "power": 9000}
print(f"{player['name']} power level: {player['power']}")
```

The outer f-string uses double quotes and the dictionary keys use single quotes. The reverse quote style also works:

```python
print(f'{player["name"]} power level: {player["power"]}')
```

### 6.3 Formatting Specifiers Cheat Sheet (`:{specifier}`)

Appending a colon `:` inside `{}` gives precise control over presentation:

| Specifier | Purpose                               | Code Example         | Output           |
| :-------- | :------------------------------------ | :------------------- | :--------------- |
| `:.2f`  | Fixed decimal places (float rounding) | `f"{12.3456:.2f}"` | `'12.35'`      |
| `:.0f`  | No decimal places                     | `f"{12.3456:.0f}"` | `'12'`         |
| `:.2e`  | Scientific notation, 2 digits after decimal | `f"{12.3456:.2e}"` | `'1.23e+01'` |
| `:,`    | Thousands separator                   | `f"{1000000:,}"`   | `'1,000,000'`  |
| `:.1%`  | Format as percentage                  | `f"{0.856:.1%}"`   | `'85.6%'`      |
| `:>10`  | Right-align in 10-char width          | `f"{'text':>10}"`  | `'      text'` |
| `:<10`  | Left-align in 10-char width           | `f"{'text':<10}"`  | `'text      '` |
| `:^10`  | Center-align in 10-char width         | `f"{'text':^10}"`  | `'   text   '` |
| `:04d`  | Zero-pad integer to 4 digits          | `f"{7:04d}"`       | `'0007'`       |

### 6.4 Set the Number of Decimal Places with an f-string

Use `:.nf` inside an f-string to display a float with exactly `n` digits after the decimal point:

```python
price = 19.987654

print(f"Price: {price:.2f}")
```

Output:

```text
Price: 19.99
```

The parts mean:
- `:` begins the format specification.
- `.2` requests two digits after the decimal point.
- `f` selects fixed-point formatting.

### 6.5 Compare Different Precision Values

```python
number = 3.1415926535

print(f"{number:.1f}")
print(f"{number:.2f}")
print(f"{number:.3f}")
print(f"{number:.4f}")
```

Output:

```text
3.1
3.14
3.142
3.1416
```

Formatting rounds the displayed number to the requested number of decimal places. It does not change the original variable:

```python
number = 3.1415926535
formatted = f"{number:.2f}"

print(formatted)  # 3.14 (a string)
print(number)     # 3.1415926535 (the original float)
```

### 6.6 Formatting vs. Rounding the Numeric Value

An f-string produces a string for display. If you need a rounded numeric value for further calculations, use `round()`:

```python
number = 3.1415926535

display_value = f"{number:.2f}"
rounded_value = round(number, 2)

print(display_value, type(display_value))
print(rounded_value, type(rounded_value))
```

Output:

```text
3.14 <class 'str'>
3.14 <class 'float'>
```

**Mental model:** `f"{value:.2f}"` controls how the float is presented as text. It does not permanently limit the precision stored in the original variable.

### 6.7 Pro-Tips: Debugging & Literal Braces

#### Self-Documenting Debugging: `{var=}` (Python 3.8+)

Instead of typing `print(f"total = {total}")`:

```python
total = 150
print(f"{total=}")  # Output: total=150
```

#### Literal Curly Braces (`{{` and `}}`)

To output real curly braces without triggering evaluation, double them up:

```python
code_snippet = f"function() {{ return {total}; }}"
# Output: 'function() { return 150; }'
```

---

## 7. Floats vs. Decimals

### 7.1 Float: Binary Floating-Point

A Python `float` stores a number using binary floating-point representation (base 2). Some decimal fractions cannot be represented exactly in binary, so the stored value is a close approximation.

```python
print(0.1 + 0.2)
```

Output:

```text
0.30000000000000004
```

This is a normal floating-point representation limitation, not a Python bug. Floats are fast and are appropriate for many general, scientific and statistical calculations.

### 7.2 Decimal: Decimal Arithmetic

The `decimal` module provides the `Decimal` type, which represents decimal values directly. Construct Decimal values from strings when you want to preserve the intended decimal input:

```python
from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.2")

print(a + b)
```

Output:

```text
0.3
```

### 7.3 Why Use a String to Create a Decimal?

Prefer:

```python
Decimal("0.1")
```

Avoid:

```python
Decimal(0.1)
```

In the second example, Python first creates the approximate float value `0.1`; Decimal then receives that approximation. It cannot recover the original exact decimal fraction from the float.

### 7.4 A Money Example

```python
from decimal import Decimal

price = Decimal("19.99")
quantity = Decimal("3")
total = price * quantity

print(total)
```

Output:

```text
59.97
```

Decimal is often a better choice for financial calculations where decimal arithmetic and controlled rounding matter.

### 7.5 Decimal Does Not Mean Unlimited Precision

Decimal arithmetic uses a configurable precision context (28 significant digits by default). Operations such as division can therefore still be rounded according to that context. For fixed decimal places, use `.quantize()` with an explicit rounding policy when appropriate:

```python
from decimal import Decimal, ROUND_HALF_UP

amount = Decimal("10.235")
rounded_amount = amount.quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP
)

print(rounded_amount)
```

Output:

```text
10.24
```

### 7.6 Do Not Mix Floats and Decimals Directly

```python
from decimal import Decimal

# This raises TypeError:
# result = Decimal("0.1") + 0.2
```

Convert values deliberately so the calculation uses one numeric type consistently.

### 7.7 Comparison

| Feature | `float` | `Decimal` |
| :--- | :--- | :--- |
| Representation | Binary floating-point | Decimal arithmetic |
| Exact decimal fractions such as 0.1 | Not always | Yes, when constructed from a string |
| Typical use | Scientific, statistical and general calculations | Financial calculations and decimal-sensitive rules |
| Performance | Generally faster | Generally slower |
| Rounding control | Formatting, `round()`, numeric operations | Context precision and explicit rounding such as `.quantize()` |

**Mental model:** Use `float` for fast approximate binary floating-point calculations. Use `Decimal("...")` when decimal representation and predictable decimal rounding are important. Decimal avoids binary representation error for decimal inputs, but you still need to choose an appropriate precision and rounding policy.

---

# Part 4 — Data Structures & Comprehensions

## 8. Core Python Built-in Data Structures

### 8.1 Overview & Comparison

| Data Structure       | Syntax         | Ordered?   | Mutable?              | Duplicates?                      | Indexable / Slicing? | Primary Use Case                                        |
| :------------------- | :------------- | :--------- | :-------------------- | :------------------------------- | :------------------- | :------------------------------------------------------ |
| **List**       | `[1, 2, 3]`  | Yes        | Yes                   | Yes                              | Yes (`items[0]`)   | Ordered sequences requiring dynamic modifications.      |
| **Tuple**      | `(1, 2, 3)`  | Yes        | No                    | Yes                              | Yes (`point[0]`)   | Immutable records, coordinates, function return values. |
| **Dictionary** | `{"k": "v"}` | Yes (3.7+) | Keys: No; Values: Yes | Keys: Unique; Values: Duplicates | By Key (`d["k"]`)  | Key-value mapping, metadata storage, fast lookups.      |
| **Set**        | `{1, 2, 3}`  | No         | Yes                   | No (Strictly unique)             | No (Unindexed)       | Deduplication, membership testing (`in`), math sets.  |

### 8.2 Lists (`list`) — Ordered & Mutable Sequence

* **Characteristics:** Elements can be added, modified, or removed in place (see the mutability pitfall below).

```python
inventory = ["switch", "router", "cable"]

# Dynamic modification
inventory.append("firewall")      # Appends to the end
inventory.insert(1, "patch_bay")  # Inserts at index 1
removed_item = inventory.pop()    # Removes and returns last element ("firewall")

# Slicing: [start:stop:step] (Stop index is non-inclusive)
sub_list = inventory[0:2]         # ["switch", "patch_bay"]
```

### 8.3 Why Does `del` Not Use Parentheses?

`del` is a Python keyword that introduces a deletion statement. It is not a function or an object method, so it is written directly before the target:

```python
numbers = [10, 20, 30]
del numbers[0]

print(numbers)  # [20, 30]
```

It can delete a variable name, a collection item, or a slice:

```python
del age                         # Delete the name age
del squirrels_by_park["Park"]   # Delete a dictionary entry
del numbers[0:2]                # Delete a slice of a list
```

### 8.4 Compare `del` with `.pop()` and `.remove()`

```python
numbers = [10, 20, 30]

removed = numbers.pop(0)
print(removed)  # 10
print(numbers)  # [20, 30]
```

`.pop()` is a list method: it removes an item and returns the removed value.

```python
numbers = [10, 20, 30]
del numbers[0]
print(numbers)  # [20, 30]
```

The `del` statement removes the selected item but does not produce a value that can be assigned to a variable.

`.remove(value)` is another list method. It removes the first matching value, rather than an item selected by index:

```python
numbers = [10, 20, 30]
numbers.remove(20)
print(numbers)  # [10, 30]
```

| Syntax                 | Category          | Selects by                   | Returns removed value? |
| :--------------------- | :---------------- | :--------------------------- | :--------------------- |
| `del numbers[0]`     | Keyword statement | Index / slice                | No                     |
| `numbers.pop(0)`     | List method       | Index (last item if omitted) | Yes                    |
| `numbers.remove(20)` | List method       | Value                        | No                     |

**Mental model:** `del` is an instruction in Python's syntax. `.pop()` and `.remove()` are methods called on a list object. Parentheses are used to call methods and functions; they are not required for keyword statements such as `del`, `for`, or `if`.

### 8.5 Mutability & In-Place Mutation: The Desk vs. Photocopy Mental Model

#### The Mutability Divide

* **Immutable Types (`str`, `tuple`, `int`, `float`, `bool`):** Cannot be modified in place in memory. Methods called on them **always return a brand-new object**.
  ```python
  text = "hello"
  text.upper()              # Does NOT change 'text'!
  print(text)               # Still "hello"
  clean_text = text.upper()  # Required: assign to capture the new string
  ```
* **Mutable Types (`list`, `dict`, `set`):** Can be updated directly in place. Methods designed to change the collection (like `.sort()`, `.append()`, `.reverse()`) operate directly on the existing object in memory and return `None`.

### 8.6 In-Place `.sort()` vs. Built-in `sorted()`

| Approach                                  | Analogy                                                                                  | What happens to original?    | Return Value              | Typical Usage                                             |
| :---------------------------------------- | :--------------------------------------------------------------------------------------- | :--------------------------- | :------------------------ | :-------------------------------------------------------- |
| **`list.sort()` (Method)**        | **Rearranging your desk:** Physically reorders items in place.                     | Modified directly in memory. | `None`                  | `base_tags.sort()` *(Stand-alone line; never assign)* |
| **`sorted(iterable)` (Function)** | **Making a photocopy:** Copies the items, sorts them, and hands you the new stack. | Untouched / unchanged.       | Brand-new sorted `list` | `sorted_tags = sorted(base_tags)`                       |

#### Common Bug & Idiomatic Fixes:

```python
tags = ["security", "audit", "compliance"]

# ❌ BUG: .sort() modifies tags in place and returns None!
sorted_tags = tags.sort()
print(sorted_tags)  # None
print(tags)         # ['audit', 'compliance', 'security']

# ✅ FIX 1: New sorted list without modifying original
sorted_tags = sorted(tags)
print(sorted_tags)  # ['audit', 'compliance', 'security']
print(tags)         # ['security', 'audit', 'compliance'] (original untouched)

# ✅ FIX 2: Sort in place (when you don't need to preserve original order)
tags.sort()
print(tags)         # ['audit', 'compliance', 'security']
```

---

## 9. Comprehensions (List, Dict, and Set)

Comprehensions provide a concise, readable, and highly optimized syntax (executed in C-level bytecode) for transforming and filtering collections without writing manual `for` loops and `.append()` statements.

### 9.1 The Blueprint: Filtering in a List Comprehension

When you want to **filter out items** (keep only items that satisfy a condition), the `if` clause is placed at the **very end**:

$$
\text{[}\;\underbrace{\text{output\_expression}}_{\text{what to calculate / return}}\quad\underbrace{\text{for item in iterable}}_{\text{the loop}}\quad\underbrace{\text{if condition}}_{\text{the filter}}\text{]}
$$

```python
# Standard for-loop equivalent:
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x ** 2)

# List Comprehension (concise & idiomatic):
squares = [x ** 2 for x in range(10) if x % 2 == 0]
```

### 9.2 Crucial Syntax Distinction: Filter (`if` at end) vs. Ternary (`if/else` at front)

The position of the conditional statement completely changes its operational role:

| Position               | Syntax Structure                                  | Purpose                                                                                                           | Mental Model                                                 |
| :--------------------- | :------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------- |
| **At the End**   | `[expr for item in iter if cond]`               | **Filtering:** Drops items that evaluate to `False`. Output list can be shorter than input.               | The Bouncer: "Only let matching items through."              |
| **At the Front** | `[expr_a if cond else expr_b for item in iter]` | **Transforming (Ternary):** Every item is kept, but its output format changes. Output length matches input. | The Fork in the Road: "If condition, do A; otherwise, do B." |

```python
nums = [1, 2, 3, 4, 5, 6]

# Filter (End): Drops odd numbers completely
evens_only = [x for x in nums if x % 2 == 0]
# Result: [2, 4, 6] (length: 3)

# Ternary (Front): Transforms odds to 'ODD', keeps evens
labeled = [x if x % 2 == 0 else "ODD" for x in nums]
# Result: ['ODD', 2, 'ODD', 4, 'ODD', 6] (length: 6)
```

### 9.3 Multiple Conditions in Expressions: Simulating `elif` Inline

#### Why does Python NOT allow `elif` inline?

`elif` is a statement keyword reserved for multi-line control flow blocks. Python expressions only accept the ternary syntax `A if condition else B`. To simulate `elif`, nest additional ternary expressions inside the `else` branch:

```python
# Multi-line statement block:
def categorize(val):
    if val > 100:
        return "HIGH"
    elif val > 50:
        return "MED"
    else:
        return "LOW"

# Chaining branches inline:
# ValueA if cond1 else (ValueB if cond2 else ValueC)
ratings = [
    "HIGH" if v > 100 else ("MED" if v > 50 else "LOW")
    for v in [120, 75, 20]
]
# Result: ['HIGH', 'MED', 'LOW']
```

### 9.4 Nested List Comprehensions & 2D Matrices

Nested list comprehensions allow you to process matrices (grids of rows and columns) cleanly.

#### The Mental Model: "Boxes Inside a Box" (`[[ ... ]]`)

* **Outer Comprehension:** Loops over each row (outer box).
* **Inner Comprehension:** Loops over each item inside that row (inner items).

```python
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# Pattern 1: Transforming Every Element (Keep Shape)
# For every row, divide each value by 10.0:
scaled = [[val / 10.0 for val in row] for row in matrix]
# Result: [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0], [7.0, 8.0, 9.0]]

# Pattern 2: Matrix Transposition (Swap Rows & Columns)
# There is no built-in "column" in Python. To get column i, pull row[i] from each row!
transposed = [[row[i] for row in matrix] for i in range(3)]
# Result: [[10, 40, 70], [20, 50, 80], [30, 60, 90]]
```

#### Loop Architecture: Accumulator vs. The "Empty Bucket" (Per-Iteration Reset)

When constructing 2D structures with standard `for` loops:

* **The Outer Accumulator (`transposed = []`):** Declared **outside** both loops to collect the finished rows.
* **The Per-Iteration Reset (`new_row = []`):** Must be declared **inside the outer loop**, so it empties itself before building the next row.

```python
# Procedural equivalent of matrix transposition:
transposed = []  # Outer accumulator
for col_idx in range(len(matrix[0])):
    new_row = []  # Fresh bucket per column
    for row in matrix:
        new_row.append(row[col_idx])
    transposed.append(new_row)
```

### 9.5 Dictionary Comprehensions

Dictionary comprehensions construct dictionaries in a single expression using `{key_expr: val_expr for item in collection}`.

#### Pattern 1: Parallel Sequences with `zip()`

Combine two separate lists (one of keys, one of values) into a dictionary:

```python
names = ["latency_ms", "throughput_rps"]
values = [42.1, 1420.0]

# Unpack the 2-element tuple from zip directly into key: value
telemetry = {k: v for k, v in zip(names, values)}
# Output: {'latency_ms': 42.1, 'throughput_rps': 1420.0}
```

#### Pattern 2: Inverting and Filtering Existing Dictionaries

To swap keys and values or filter an existing dictionary, loop over `dict.items()` using tuple unpacking:

```python
ports = {80: "HTTP", 443: "HTTPS", 22: "SSH"}

# Invert (service becomes key, port becomes value) with filter:
inverted = {service: port for port, service in ports.items() if port > 50}
# Output: {'HTTP': 80, 'HTTPS': 443}
```

### 9.6 Comprehension Scope vs. Loop Variable "Leaking"

In Python 3, comprehensions possess their own **isolated local scope**, preventing accidental variable overwrites:

| Structure                                      | Variable Scope            | Can you access variables after loop?                                         |
| :--------------------------------------------- | :------------------------ | :--------------------------------------------------------------------------- |
| **Comprehension** (`[...]`, `{...}`) | **Private Scope**   | ❌ No (`NameError`). Variables vanish when comprehension finishes.         |
| **Traditional `for` loop**             | **Enclosing Scope** | ✅ Yes. Variables retain whatever value was assigned in the final iteration. |

```python
# 1. Comprehension: Clean isolation
new_dict = {s: p for p, s in ports.items()}
# print(s)  # Raises NameError: name 's' is not defined

# 2. Traditional loop: Variable leaks into scope
for p, s in ports.items():
    pass
print(s)  # Prints 'SSH' (persists in memory)
```

---

## 10. Dictionaries: Nested Data, Adding, Updating & Deleting

### 10.1 Understand the Nested Structure First

A dictionary can store a list as its value, and that list can contain other dictionaries:

```python
squirrels_by_park = {
    "Union Square Park": [
        {"primary_fur_color": "Gray"},
        {"primary_fur_color": "Black"}
    ]
}
```

The structure is:

- Outer dictionary key: park name.
- Outer dictionary value: a list of squirrel records.
- Each item in the list: a dictionary describing one squirrel.
- Inner dictionary key: a detail such as `"primary_fur_color"`.

To access the squirrel records for one park:

```python
squirrels_by_park["Union Square Park"]
```

To access the first squirrel's fur colour:

```python
squirrels_by_park["Union Square Park"][0]["primary_fur_color"]
```

This follows the nesting from outside to inside: dictionary key, list index, inner dictionary key.

### 10.2 Add a New Park with Dictionary Assignment

```python
squirrels_by_park["Madison Square Park"] = squirrels_madison
```

The general pattern is `dictionary[key] = value`. If the key is new, a new entry is created. If the key already exists, its value is replaced.

### 10.3 Add or Replace an Entry with `.update()`

The dictionary method `.update()` adds key-value pairs from another mapping or from an iterable of key-value pairs.

Suppose `squirrels_union` is one tuple containing a park name and its list of squirrel records:

```python
squirrels_union = (
    "Union Square Park",
    [{"primary_fur_color": "Gray"}]
)
```

Wrap that pair in a list when passing it as an iterable of pairs:

```python
squirrels_by_park.update([squirrels_union])
```

The outer list contains one key-value pair. The update operation adds the key if it is new or replaces the value if the key already exists.

### 10.4 Removing a Dictionary Entry: `del` vs. `.pop()`

The same `del` vs. `.pop()` distinction shown for lists in Chapter 8 applies to dictionaries:

```python
# Remove the entry, without saving its value
del squirrels_by_park["Madison Square Park"]

# Remove the entry and save its value
squirrels_madison = squirrels_by_park.pop("Madison Square Park")
```

This is invalid syntax:

```python
squirrels_madison = del squirrels_by_park["Madison Square Park"]
```

The reason is that `del` is a statement, not an expression that returns a value. It cannot be used on the right-hand side of an assignment.

The dictionary method `.pop()` can also accept a default value:

```python
squirrels_city_hall = squirrels_by_park.pop("City Hall Park", {})
```

If the key exists, `.pop()` removes it and returns its value. If the key does not exist, it returns the supplied default (`{}` here) rather than raising a `KeyError`. Without a default argument, a missing key raises `KeyError`.

| Goal                                   | Correct syntax                                  |
| :------------------------------------- | :---------------------------------------------- |
| Delete a key without keeping its value | `del dictionary[key]`                         |
| Remove a key and keep its value        | `saved_value = dictionary.pop(key)`           |
| Remove a key safely with a fallback    | `saved_value = dictionary.pop(key, fallback)` |

### 10.5 Looping Directly Over a Dictionary

```python
for park_name in squirrels_by_park:
    print(park_name)
```

Iterating directly over a dictionary gives its keys by default. Here, `park_name` receives each park name.

To access the value for the current park, use:

```python
squirrels_by_park[park_name]
```

That value is the list of squirrel dictionaries for that park.

### 10.6 Nested List Comprehension with `.get()`

```python
for park_name in squirrels_by_park:
    print(
        park_name,
        [
            squirrel.get("primary_fur_color", "N/A")
            for squirrel in squirrels_by_park[park_name]
        ]
    )
```

Read the inner list comprehension from right to left:

1. `squirrels_by_park[park_name]` retrieves the list of squirrel dictionaries for the current park.
2. `for squirrel in ...` visits each dictionary in that list.
3. `squirrel.get("primary_fur_color", "N/A")` retrieves the fur colour, or returns `"N/A"` if that key is absent.
4. The square brackets collect the returned colours into a new list.
5. `print()` displays the park name and the list of colours.

The string `"N/A"` is an ordinary fallback value chosen by the programmer; it is not a special Python keyword.

### 10.7 The Overall Pattern

| Code                            | Purpose                                          |
| :------------------------------ | :----------------------------------------------- |
| `dictionary[key] = value`     | Add or replace one dictionary entry              |
| `dictionary.update([pair])`   | Add or replace entries from key-value pairs      |
| `for key in dictionary`       | Loop over dictionary keys                        |
| `dictionary[key]`             | Retrieve the value for that key                  |
| `for item in dictionary[key]` | Loop over items in the value's list              |
| `item.get("field", fallback)` | Safely retrieve a field from an inner dictionary |

**Mental model:** First choose the park in the outer dictionary. That gives you a list of squirrels. Then visit each squirrel dictionary and retrieve the field you need. The nested list comprehension performs the last two operations compactly.

---

## 11. Counting: `len()`, `.count()`, Tallies & `collections`

### 11.1 The Main Difference

- `len(object)` is a built-in Python function that returns the number of items in an object (or characters in a string).
- `.count(value)` is a method on sequence types such as lists, tuples and strings. It counts occurrences of a specified value or substring.

### 11.2 `len()`: Count All Items

```python
cities = ["Lisbon", "Madrid", "Paris", "Lisbon"]

print(len(cities))
```

Output:

```text
4
```

There are four list elements. Repeated values are still separate elements and are all included.

### 11.3 `.count()`: Count Matching Values

```python
cities = ["Lisbon", "Madrid", "Paris", "Lisbon"]

print(cities.count("Lisbon"))
print(cities.count("Madrid"))
print(cities.count("Berlin"))
```

Output:

```text
2
1
0
```

The method counts how many list elements are equal to the value provided. If there are no matches, it returns zero.

The same method is available on tuples:

```python
codes = ("200", "404", "200", "500")
print(codes.count("200"))  # 2
```

### 11.4 Counting Substrings in a String

For strings, `.count()` counts occurrences of a substring:

```python
text = "Python is great. Python is powerful."

print(len(text))
print(text.count("Python"))
```

Output:

```text
37
2
```

`len(text)` counts every character, including spaces and punctuation. `text.count("Python")` counts occurrences of the substring.

String `.count()` counts non-overlapping occurrences:

```python
print("aaaa".count("aa"))  # 2
```

### 11.5 What About Dictionaries and Pandas?

For a dictionary, `len(dictionary)` returns the number of key-value entries (keys). Dictionaries do not have the same built-in `.count()` method as lists, tuples and strings.

For a Pandas Series, there is an important distinction:

- `len(series)` counts all rows, including missing values.
- `series.count()` counts only non-missing values.

```python
import pandas as pd

values = pd.Series([10, None, 20, 10])

print(len(values))     # 4
print(values.count())  # 3
```

### 11.6 Comparison

| Expression | What it counts |
| :--- | :--- |
| `len(my_list)` | Every element in the list |
| `my_list.count("Lisbon")` | Elements equal to `"Lisbon"` |
| `len(my_string)` | Every character in the string |
| `my_string.count("Py")` | Occurrences of the substring `"Py"` |
| `len(my_dict)` | Number of dictionary entries |
| `len(series)` | All rows in a Pandas Series |
| `series.count()` | Non-missing values in a Pandas Series |

**Mental model:** `len()` asks "How many items are here?" while `.count(value)` asks "How many times does this particular value occur?" In Pandas, `.count()` has a special behaviour: it excludes missing values.

### 11.7 Frequency Tables & The Deduplication/Order Trap

When generating frequency counts or unique mappings, combining `set()` and `sorted()` is common, but their order of nesting matters:

#### The Trap: `set(sorted(data))` Scrambles Order

* `sorted(data)` produces a brand-new sorted list.
* Passing that sorted list into `set(...)` deduplicates items, but **a `set` is fundamentally an unordered collection** (keyed by hash table).
* The set discards the sorting!

#### The Fix: `sorted(set(data))`

* **Deduplicate first**: `set(data)` strips duplicates into unique values.
* **Sort second**: `sorted(...)` takes the set and returns an ordered list.
* Because Python 3.7+ dictionaries preserve insertion order, iterating over `sorted(set(data))` ensures the dictionary keys remain sorted.

```python
http_codes = ["200", "200", "404", "500", "200", "404", "200", "503", "401", "200"]

# ❌ Scrambled order (set strips the sort):
# {code: http_codes.count(code) for code in set(sorted(http_codes))}

# ✅ Preserves sorted keys:
freq_map = {code: http_codes.count(code) for code in sorted(set(http_codes))}
# Output: {'200': 5, '401': 1, '404': 2, '500': 1, '503': 1}
```

> [!NOTE]
> **Performance Deep-Dive: $O(N^2)$ vs. $O(N)$ (The "Hidden Loop" Trap)**

#### The Mental Model: The Jar of Coins (Counting Frequencies)

Imagine you have a jar containing 1,000 mixed coins (Pennies, Nickels, Dimes, Quarters):

1. **The `.count()` inside a Comprehension (The Forgetful Counter - $O(N^2)$):**

   * **Step 1:** You dump out all 1,000 coins and inspect every single coin to count only the **Pennies**. You put all 1,000 coins back into the jar.
   * **Step 2:** Next, you dump out all 1,000 coins *again* from start to finish to count only the **Nickels**. You put them all back.
   * **Step 3:** You dump out all 1,000 coins *again* for **Dimes**...
   * **The Flaw:** Even though you only wrote one `for` loop, `.count()` is secretly a **hidden loop** that re-reads the entire collection from index 0 to the end every single time!
   * Total inspections: $U \text{ (unique types)} \times N \text{ (total coins)}$. If there are $N$ items, operations scale toward $N \times N = N^2$.
2. **The Tally Sheet Approach (`collections.Counter` or single loop - $O(N)$):**

   * You take a blank sheet of paper (a hash table / dictionary).
   * You dump out the jar **once**. You look at each coin exactly one time and place a tick mark next to its name on the sheet.
   * When the jar is empty, you are done! You only looked at 1,000 coins total ($N$ operations).

#### Hidden Loop Anatomy

```python
# What you write (looks like 1 loop):
freq = {code: http_codes.count(code) for code in set(http_codes)}

# What Python ACTUALLY executes behind the scenes (2 nested loops!):
freq = {}
for code in set(http_codes):            # Loop 1: Outer loop
    # --- HIDDEN LOOP START (.count) ---
    tally = 0
    for item in http_codes:             # Loop 2: Scans whole list again!
        if item == code:
            tally += 1
    # --- HIDDEN LOOP END ---
    freq[code] = tally
```

#### Speed Comparison Summary

| Approach                                    | How it Works                               | 10 Items             | 1,000 Items      | 1,000,000 Items                           |
| :------------------------------------------ | :----------------------------------------- | :------------------- | :--------------- | :---------------------------------------- |
| **`.count()` in loop ($O(N^2)$)** | Re-scans entire list for each unique item. | 100 checks (instant) | 1,000,000 checks | 1,000,000,000,000 checks (hangs/freezes!) |
| **`Counter` / 1 pass ($O(N)$)**   | Scans list once, tallying into hash table. | 10 checks            | 1,000 checks     | 1,000,000 checks (fast!)                  |

### 11.8 The Dictionary Tally Pattern: Initialization vs. Accumulation

When counting occurrences across data streams (like chunked pandas DataFrames or log streams), dictionaries serve as the primary tally sheet.

#### The Core Problem: Why `d[key] += 1` Crashes on New Keys

`d[key] += 1` is shorthand for:

```python
d[key] = d[key] + 1
```

To calculate the right-hand side (`d[key] + 1`), Python must first look up the current value of `d[key]`. If `key` is not yet in `d`, Python raises an immediate `KeyError`! You cannot add 1 to something that does not exist.

#### Pattern 1: Explicit `if / else` Branching

* **First sight (`else`):** Initialize the count with `= 1`.
* **Subsequent sightings (`if`):** Increment the existing count with `+= 1`.

```python
regional_orders = {}

for region in chunk["region"]:
    if region in regional_orders:
        regional_orders[region] += 1    # Accumulate
    else:
        regional_orders[region] = 1     # Initialize
```

#### Step-by-Step State Trace:

| Stream Item | Condition Met?         | Action Executed                  | Dictionary State           |
| :---------- | :--------------------- | :------------------------------- | :------------------------- |
| `"EMEA"`  | `region not in dict` | `regional_orders["EMEA"] = 1`  | `{"EMEA": 1}`            |
| `"APAC"`  | `region not in dict` | `regional_orders["APAC"] = 1`  | `{"EMEA": 1, "APAC": 1}` |
| `"EMEA"`  | `region in dict`     | `regional_orders["EMEA"] += 1` | `{"EMEA": 2, "APAC": 1}` |

#### Pattern 2: The Idiomatic `.get(key, 0) + 1` Shortcut

Instead of a 4-line `if/else`, Python's `.get(key, default)` method provides a safe fallback:

* If `region` exists, `.get(region, 0)` returns its current integer count.
* If `region` does NOT exist, `.get(region, 0)` safely returns `0` without raising a `KeyError`.
* Adding `+ 1` seamlessly handles both initialization ($0 + 1 = 1$) and accumulation ($N + 1$):

```python
regional_orders[region] = regional_orders.get(region, 0) + 1
```

> [!TIP]
> **Defensive Dictionary Ingestion (`.get()`):**
> Beyond counting, `.get(key, default)` is the standard defensive tool for missing or optional fields in raw API data (e.g., `server.get("cluster", "unassigned")`).

### 11.9 Specialised Containers in `collections`

Python's standard-library `collections` module provides specialised container tools. They extend or simplify common ways of storing data. They are imported from the module; no external installation is needed.

```python
from collections import defaultdict, Counter, namedtuple
```

These names are not all the same kind of object:
- `defaultdict` is a class (a specialised dictionary).
- `Counter` is a class (a dictionary subclass designed for counting).
- `namedtuple` is a factory function that creates a new tuple subclass (covered with classes in Chapter 19).

### 11.10 `defaultdict`: A Dictionary with a Default Factory

A normal dictionary lookup for a missing key raises `KeyError`. You can avoid this with `.get()`, or use `defaultdict` to automatically create a default value when a missing key is accessed with square brackets.

```python
from collections import defaultdict

country_counts = defaultdict(int)

country_counts["Portugal"] += 1
country_counts["Portugal"] += 1
country_counts["Spain"] += 1

print(country_counts)
```

Output:

```text
defaultdict(<class 'int'>, {'Portugal': 2, 'Spain': 1})
```

The argument `int` is the default factory. When a missing key is accessed with `country_counts["Portugal"]`, the factory is called to produce the default value. Since `int()` returns `0`, the increment operation can start at zero.

Other common default factories:
- `defaultdict(int)`: missing keys start with `0`.
- `defaultdict(list)`: missing keys start with an empty list.
- `defaultdict(set)`: missing keys start with an empty set.

Example for grouping values:

```python
items_by_country = defaultdict(list)
items_by_country["Portugal"].append("Order 101")
items_by_country["Portugal"].append("Order 102")

print(items_by_country["Portugal"])
```

Output:

```text
['Order 101', 'Order 102']
```

Important detail: the default factory is triggered by missing-key access such as `dictionary[key]`. Calling `.get(key)` does not create a missing entry or invoke the default factory.

### 11.11 `Counter`: Count Occurrences

`Counter` counts how often elements occur in an iterable and stores the counts in a dictionary-like object.

```python
from collections import Counter

countries = [
    "Portugal", "Spain", "Portugal",
    "France", "Spain", "Portugal"
]

country_counts = Counter(countries)

print(country_counts)
print(country_counts["Portugal"])
print(country_counts.most_common(2))
```

Output:

```text
Counter({'Portugal': 3, 'Spain': 2, 'France': 1})
3
[('Portugal', 3), ('Spain', 2)]
```

Useful features:
- `Counter(iterable)` builds counts from values.
- `counter[value]` retrieves a count; an unseen value returns `0`.
- `counter.most_common(n)` returns the `n` most common elements and their counts.

---

## 12. When to Use Quotes Inside Square Brackets

Square brackets `[]` are used for different kinds of access in Python. Whether the value inside needs quotation marks depends on what you are using to access the data.

### 12.1 Dictionary: Literal String Keys Need Quotes

```python
penguin = {
    "species": "Gentoo",
    "body_mass": 5000,
    "sex": "MALE"
}

print(penguin["species"])  # Gentoo
```

The key `"species"` is a string, so it is written in quotation marks. Without quotes, Python treats `species` as a variable name.

### 12.2 A Key Stored in a Variable Does Not Need Quotes

```python
key_name = "species"
print(penguin[key_name])  # Gentoo
```

- `penguin["key_name"]` looks for a literal key named `key_name`.
- `penguin[key_name]` uses the value stored in the variable `key_name`, which is `"species"`.

### 12.3 Lists Use Integer Indexes

```python
cities = ["Lisbon", "Madrid", "Paris"]

print(cities[0])    # Lisbon
# cities["0"]       # TypeError: list indices must be integers or slices
```

A normal Python list is accessed by integer position, so use `0`, `1`, or `2` without quotes.

### 12.4 Pandas Column Names Usually Need Quotes

```python
df["Country"]
df["Total Population"]
```

Column names are strings. If the column name is stored in a variable, use the variable without quotes:

```python
column_name = "Country"
df[column_name]
```

For Boolean filtering:

```python
df[df["Country"] == "Portugal"]
```

- `df["Country"]` selects the column named Country.
- `== "Portugal"` compares each value with the string Portugal.
- The outer `df[...]` selects rows where the condition is True.

### 12.5 Quick Reference

| Expression | What is inside `[]`? | Quotes? |
| :--- | :--- | :--- |
| `cities[0]` | Integer list index | No |
| `penguin["species"]` | Literal string dictionary key | Yes |
| `penguin[key_name]` | Variable containing a key | No |
| `df["Country"]` | Literal string column name | Yes |
| `df[column_name]` | Variable containing a column name | No |

**Mental model:** Use quotes when writing a literal string key or column name. Do not add quotes around a variable or an integer index.

---

# Part 5 — Iteration & Laziness

## 13. The Iteration Protocol: Iterables, Iterators, `iter()` & `next()`

### 13.1 The Purpose of `iter()`

The built-in `iter()` function takes an iterable and returns an iterator from it.

An **iterable** is an object that Python can loop over, such as a list, tuple, string, dictionary, or Pandas DataFrame. An **iterator** is an object that supplies values one at a time and remembers its current position.

```python
cities = ["Lisbon", "Madrid", "Paris"]

city_iterator = iter(cities)

print(type(cities))          # <class 'list'>
print(type(city_iterator))   # <class 'list_iterator'>
```

The list stores its elements. The iterator provides access to those elements one by one.

### 13.2 The Architectural Distinction: Iterable vs. Iterator

| Feature                     | Iterable                                                    | Iterator                                                                  |
| :-------------------------- | :---------------------------------------------------------- | :------------------------------------------------------------------------ |
| **Definition**        | A container/collection that can yield an iterator.          | A stateful stream producing one item at a time.                           |
| **Dunder Methods**    | Implements `__iter__()`.                                  | Implements both `__iter__()` and `__next__()`.                        |
| **State Tracking**    | No memory of traversal position.                            | Tracks its current index/pointer in memory.                               |
| **Memory Footprint**  | Stores all elements in memory ($O(N)$ space).             | Evaluates lazily; holds one element at a time ($O(1)$ space).           |
| **Reuse**             | Can be traversed repeatedly.                                | **Consumable:** Exhausts after one pass; cannot be reset.           |
| **Direct Operations** | Supports indexing/slicing (if sequence) and `len()`.      | No `len()`, cannot be indexed (`it[0]` raises `TypeError`).         |
| **Built-in Examples** | `list`, `tuple`, `str`, `dict`, `set`, `range`. | `<list_iterator>`, `<zip>`, `<enumerate>`, `<map>`, `<filter>`. |

### 13.3 The Iteration Protocol: `iter()` and `next()`

```python
# 1. Start with an iterable (a collection)
departments = ["Logistics", "Procurement", "Finance"]

# 2. Convert to an iterator using iter()
dept_stream = iter(departments)
print(type(dept_stream))  # <class 'list_iterator'>

# 3. Pull items manually one by one with next()
print(next(dept_stream))  # "Logistics"
print(next(dept_stream))  # "Procurement"
print(next(dept_stream))  # "Finance"

# 4. Pulling past the end raises StopIteration
# next(dept_stream)  # Raises: StopIteration

# 5. Safe traversal with fallback default value
item = next(dept_stream, "END_OF_QUEUE")
print(item)  # "END_OF_QUEUE"
```

`iter()` creates the iterator; `next()` requests the next value from it. Each call advances the iterator. After the final value, another call to `next()` raises `StopIteration`, signalling that there are no more values.

### 13.4 How `for` Loops Work Internally (They Call `iter()` for You)

```python
# What you write:
for item in ["ORD-101", "ORD-102"]:
    print(item)

# How Python executes it internally:
iterator = iter(["ORD-101", "ORD-102"])
while True:
    try:
        item = next(iterator)
        print(item)
    except StopIteration:
        break  # Clean exit when elements are exhausted
```

You usually do not need to call `iter()` manually when using a `for` loop. Conceptually, Python obtains an iterator from the iterable and repeatedly requests the next value until the iterator is exhausted. The `for` loop handles the `StopIteration` signal automatically.

### 13.5 `iter()` Does Not Normally Change the Original Collection

Creating an iterator does not remove elements from the original list:

```python
numbers = [10, 20, 30]
number_iterator = iter(numbers)

print(numbers)                 # [10, 20, 30]
print(next(number_iterator))   # 10
print(numbers)                 # [10, 20, 30]
```

The iterator keeps track of its own traversal position. The list remains unchanged.

### 13.6 Calling `iter()` on an Iterator

An iterator is also iterable. Calling `iter()` on an existing iterator returns that same iterator:

```python
numbers = [10, 20, 30]
number_iterator = iter(numbers)

same_iterator = iter(number_iterator)

print(same_iterator is number_iterator)  # True
```

This is why a generator or a Pandas `TextFileReader` can be used directly in a `for` loop: they are already iterators.

### 13.7 What Does Iterating Over Different Objects Produce?

The values depend on the object:

```python
# A list: its elements
for item in [10, 20, 30]:
    print(item)

# A string: its characters
for character in "CAT":
    print(character)

# A dictionary: its keys by default
settings = {"theme": "dark", "language": "English"}
for key in settings:
    print(key)
```

A Pandas DataFrame also iterates over its column labels by default, not its rows.

### 13.8 Iterable vs Iterator vs `iter()` vs `next()`

| Term                     | Meaning                                                              |
| :----------------------- | :------------------------------------------------------------------- |
| Iterable                 | An object that can provide an iterator                               |
| Iterator                 | An object that provides successive values and remembers its position |
| `iter(object)`         | Gets an iterator from an iterable                                    |
| `next(iterator)`       | Requests the next value from an iterator                             |
| `for item in iterable` | Iterates automatically, handling the iterator protocol               |

**Mental model:** `iter()` gets the iterator ready; `next()` asks it for the next item. A `for` loop does both jobs automatically as it goes through an iterable.

---

## 14. Generators: Producing Values on Demand

### 14.1 The Core Idea

A **generator** produces values one at a time, when the caller requests them, rather than building and storing the entire result as a list immediately. This is useful for processing large or potentially unbounded sequences.

Mental model: a list is a box containing all its items; a generator is a dispenser that gives you the next item when requested.

### 14.2 List vs. Generator Expression

```python
# List comprehension: builds the whole list immediately
squares_list = [x * x for x in range(1, 6)]

# Generator expression: produces each square on demand
squares_gen = (x * x for x in range(1, 6))

print(type(squares_list))  # <class 'list'>
print(type(squares_gen))   # <class 'generator'>
```

A generator expression uses parentheses around the comprehension expression. A list comprehension uses square brackets.

### 14.3 Requesting Values with `next()`

```python
numbers = (x for x in range(1, 4))

print(next(numbers))  # 1
print(next(numbers))  # 2
print(next(numbers))  # 3
# next(numbers) now raises StopIteration: there are no more values
```

Each call to `next()` advances the generator. Once exhausted, a generator does not restart automatically. A new generator must be created to iterate again.

### 14.4 Iterating with a For Loop

Most of the time, use a `for` loop rather than calling `next()` manually:

```python
numbers = (x for x in range(1, 4))

for number in numbers:
    print(number)
```

The loop requests values until the generator is exhausted and handles `StopIteration` internally.

### 14.5 Generator Functions and `yield`

A generator function is defined with `def` and uses `yield` to produce a value while preserving its execution state:

```python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

counter = count_up_to(3)

print(next(counter))  # 1
print(next(counter))  # 2
print(next(counter))  # 3
```

Unlike `return`, which exits a function, `yield` pauses the generator function and remembers its local variables and position. When the next value is requested, execution resumes after the `yield`.

#### The Pause-and-Resume Lifecycle

The table below traces this generator function:

```python
def order_process():
    print("Preparing")
    yield "Order Ready"
    print("Resuming")
    yield "Order dispatched"

gen = order_process()
```

| Action                       | What Python Actually Does                                                                                                              | What Prints / Returns                                 |
| :--------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------- |
| `gen = order_process()`    | Creates the generator object. **Does not execute any code inside the function yet.**                                             | Nothing printed.                                      |
| `next(gen)` *(1st call)* | Starts executing: runs `print('Preparing')`, then hits `yield 'Order Ready'`. **Freezes execution right here.**              | Prints `'Preparing'`, yields `'Order Ready'`.     |
| `next(gen)` *(2nd call)* | **Wakes up right where it paused.** Runs `print('Resuming')`, then hits `yield 'Order dispatched'`. **Freezes again.** | Prints `'Resuming'`, yields `'Order dispatched'`. |
| `next(gen)` *(3rd call)* | Function body reaches the end with no more `yield` statements.                                                                       | Raises `StopIteration`.                             |

#### Generator Looping Patterns: `while` vs `for ... in range()`

* **The `while` loop pattern:** Requires manual state tracking and manual incrementing (`current += 1`). Useful when the stopping condition is dynamic or depends on complex logic.
* **The `for in range()` pattern:** Automatically increments through the sequence without needing `+= 1`. Preferred when iterating through known bounds.

```python
# Pattern A: while loop (manual +=)
def count_while(limit):
    num = 1
    while num <= limit:
        yield num
        num += 1

# Pattern B: for loop (automatic stepping via range)
def count_for(limit):
    for num in range(1, limit + 1):
        yield num
```

### 14.6 Key Differences

| Feature  | List                                      | Generator                                             |
| :------- | :---------------------------------------- | :---------------------------------------------------- |
| Values   | All stored immediately                    | Produced on demand                                    |
| Memory   | Stores the collection                     | Usually stores only the current state and needed data |
| Indexing | Supports `items[0]`                     | No direct indexing                                    |
| Reuse    | Can iterate repeatedly                    | Usually exhausted after one pass                      |
| Best for | Small collections needing repeated access | Large or streamed sequences                           |

**Important terminology:** An iterable is something you can loop over; an iterator is an object that supplies the next value; a generator is a convenient kind of iterator. Generator expressions and generator functions are two ways to create generators.

---

# Part 6 — Files & Pandas

## 15. Reading Files: `with`, `.readline()` & Generators

Both `for` and `with` are compound statements. They use a colon (`:`) to introduce an indented block of code. The indentation identifies which statements belong to the compound statement.

### 15.1 The Important Difference

A `for` loop repeats its block for each item supplied by an iterable:

```python
cities = ["Lisbon", "Madrid", "Paris"]

for city in cities:
    print(city)
```

A `with` statement does not repeat its block. It uses a context manager to manage entry into and exit from an operation or resource:

```python
with open("sales.csv") as file:
    line = file.readline()
    print(line)
```

For a file, entering the `with` block opens the file and binds the file object to `file`. Leaving the block closes the file automatically, including when an exception occurs inside the block. How context managers work, and how to write your own, is covered in Chapter 20.

### 15.2 What Does `as` Mean Here?

In `with open("sales.csv") as file:`, the `as file` part assigns the value provided by the context manager to the variable `file`. In this case, that value is the opened file object.

This is different from `for city in cities:`, where `city` is assigned each successive item from the iterable.

| Syntax                     | What happens                                                                               |
| :------------------------- | :----------------------------------------------------------------------------------------- |
| `for item in iterable:`  | Repeats the block, assigning each next item to `item`                                    |
| `with resource as name:` | Enters a managed context and binds its supplied value to `name`; executes the block once |
| Colon and indentation      | Mark the body of either compound statement                                                 |

**Mental model:** `for` means "repeat this block for each item". `with` means "set up this managed context, run this block, then clean up when leaving it".

### 15.3 What Is `.readline()`?

`.readline()` is a method provided by Python file objects. It is not a Pandas method.

When a file is opened with Python's built-in `open()` function, the returned file object provides methods such as `.read()`, `.readline()` and `.readlines()`.

```python
with open("sales.csv") as file:
    header = file.readline()
    print(header)
```

The first call reads the next line from the file and returns it as a string. The file object's reading position advances, so the next call reads the following line.

### 15.4 Repeated Calls Read Successive Lines

Suppose the file contains:

```text
Country,Year,Population
Portugal,2021,1000
Spain,2021,2000
France,2022,1500
```

Then:

```python
with open("sales.csv") as file:
    first_line = file.readline()
    second_line = file.readline()

    print(first_line)
    print(second_line)
```

Output (the strings normally include their line-ending newline characters):

```text
Country,Year,Population
Portugal,2021,1000
```

At the end of the file, `.readline()` returns an empty string (`""`).

### 15.5 Generators and File Reading

File objects are iterable and can be read one line at a time. A `for` loop over a file is usually the cleanest approach:

```python
with open("sales.csv") as file:
    header = file.readline()  # Consume the header

    for line in file:
        print(line.strip())
```

The file object supplies lines as the loop requests them. This is iterator-based reading; it avoids loading every line into a list with `readlines()`.

> [!TIP]
> **How `.strip()` Works on File Lines:**
>
> - When `.readline()` reads a line, it leaves the invisible newline character (`\n`) at the end of the text.
> - Calling **`line.strip()` (with empty parentheses)** automatically cleans **all** leading and trailing whitespace characters, including newlines (`\n`), tabs (`\t`), and spaces ().
> - If you pass a specific argument like `line.strip(' ')`, Python strips *only* literal spaces and ignores `\n`, leaving the newline intact.
> - Note: `.strip()` only affects the **outer edges** (start and end) of a string; it never alters spaces in the middle of words (e.g. `"Total Population"`).

> [!WARNING]
> **Common Pitfall: Calling `.readline()` Inside `for line in file:`**
> In `for line in file:`, Python automatically advances the cursor and assigns the next line to `line`. If you call `file.readline()` inside the loop, the cursor advances a second time, silently skipping every other line. Always work directly with the loop variable (`line`).

#### File Reading Methods Compared

| Method                | What It Returns                               | Return Type               | Memory Impact                                  | Does It Parse Columns/CSVs?                          |
| :-------------------- | :-------------------------------------------- | :------------------------ | :--------------------------------------------- | :--------------------------------------------------- |
| `file.read()`       | Entire file contents as one big block of text | `str`                   | Loads entire file into RAM                     | No (sees raw text only)                              |
| `file.readline()`   | The next line only                            | `str`                   | One line per call                              | No (one raw string)                                  |
| `file.readlines()`  | Entire file split at each `\n` into a list  | `list` of `str`       | Loads all lines into RAM                       | No (each item is still a raw comma-separated string) |
| `for line in file:` | Stream yielding one line at a time on demand  | Iterator stream (`str`) | $O(1)$ memory (only 1 line in RAM at a time) | No (each line is a raw string)                       |

Each method reads from the file's **current position**: after `.readline()` has consumed the header, `.read()` and `.readlines()` return only the *remaining* contents. These are Python file-object methods, not Pandas methods.

> [!NOTE]
> **Why Doesn't `.readlines()` Produce a List of Lists? (The Two Kinds of Commas)**
> When viewing the output of `.readlines()`, it can look like Python separated everything with commas:
>
> ```python
> [
>     'OrderID,Country,Year...\n',   # <-- Element 0: One string with commas INSIDE it
>     '101,Portugal,2021...\n'       # <-- Element 1: One string with commas INSIDE it
> ]
> ```
>
> Notice the two distinct kinds of commas:
>
> 1. **Commas outside quotes (List Syntax):** Python puts commas between elements of a list (`[item1, item2]`).
> 2. **Commas inside quotes (Literal Text Characters):** These were typed into the CSV file on disk. To Python's `open()`, they are raw characters just like the letters `'P'` or `'o'`, not table columns.
>
> To convert each row string into individual column values (`[['101', 'Portugal', '2021', ...]]`), you must explicitly split each line string using `.split(',')` (or use specialized tools like the `csv` module or `pandas.read_csv`).

### 15.6 How Does This Relate to Pandas?

Pandas has its own CSV-reading function, `pd.read_csv()`, which parses CSV data into a DataFrame by default. It is separate from Python's file-object `.readline()` method.

You can use Python file reading directly:

```python
with open("sales.csv") as file:
    header = file.readline()
```

Or let Pandas parse the CSV:

```python
df = pd.read_csv("sales.csv")
```

**Mental model:** `open()` gives you a Python file object; `.readline()` reads one line from that file object. `pd.read_csv()` is a Pandas function designed to parse CSV data into tabular structures.

---

## 16. Pandas DataFrames vs. Python Lists

### 16.1 The Core Distinction: Library, Functions, and Data Structures

**Pandas** is a Python library: a collection of tools for working with structured data.

- `pd.read_csv("file.csv")` is a pandas function that reads a CSV file.
- `pd.DataFrame(data)` is a pandas constructor that creates a DataFrame.
- A **DataFrame** is the two-dimensional, labelled table object that pandas uses to store columns and rows.
- A **Series** is a one-dimensional labelled column (or row-like sequence) inside pandas.

The function and the object are not competing alternatives. A pandas function often creates or operates on a DataFrame.

### 16.2 The Same Data as Lists and as a DataFrame

With ordinary Python lists, you must manage the meaning of each position yourself:

```python
products = ["Laptop", "Mouse", "Keyboard"]
units = [5, 20, 10]
prices = [900, 25, 60]

sales = [
    ["Laptop", 5, 900],
    ["Mouse", 20, 25],
    ["Keyboard", 10, 60]
]

print(sales[0][2])  # 900: row 0, position 2
```

A DataFrame adds labels to the tabular structure:

```python
import pandas as pd

data = {
    "Product": products,
    "Units": units,
    "Price": prices
}
df = pd.DataFrame(data)

print(df["Price"])             # Select a column (returns a Series)
print(df.loc[0, "Price"])       # Select row label 0, column "Price"
print(df.iloc[0, 2])            # Select row position 0, column position 2
```

Mental model: a list is like a row of boxes whose positions you remember; a DataFrame is like a spreadsheet with named columns and row labels.

### 16.3 Reading a CSV: `read_csv()` Returns a DataFrame

```python
import pandas as pd

df = pd.read_csv("sales.csv")
print(type(df))       # pandas.core.frame.DataFrame
print(df.head())      # First five rows by default
print(df.shape)       # (number_of_rows, number_of_columns) e.g., (8, 7)
print(df.columns)     # Column labels
print(df.info())      # Column types and non-null counts
```

> [!TIP]
> **Attribute vs. Method: Why `df.shape` Has No Parentheses `()`**
>
> - **Attribute (Data / State):** What the DataFrame *knows* about itself. When Pandas loads a CSV, it already knows how many rows and columns exist. You are simply reading data from inside the box (`df.shape`, `df.columns`). **No parentheses `()`.**
> - **Method (Action / Computation):** What the DataFrame *knows how to do*. It requires Python to calculate or execute an action (`df.head()`, `df.info()`). **Requires parentheses `()`.**
>
> **The `(rows, columns)` Tuple Anatomy:**
>
> - `df.shape` returns a tuple: `(rows, columns)`.
> - Memory trick: **R**oman **C**atholic $\rightarrow$ **R**ows first, **C**olumns second.
> - An output of `(8, 7)` means the table has **8 rows** (orders 101–108) and **7 columns** (OrderID, Country, Year, etc.). It is a tuple because a table's dimensions are a fixed coordinate pair.

Compare this with Python's built-in `csv` module: it reads CSV records, but it does not automatically provide pandas' DataFrame operations. Pandas is especially convenient for filtering, selecting columns, handling missing values, grouping and calculating summaries.

### 16.4 Common DataFrame Operations

```python
# Select one column (a Series)
prices = df["Price"]

# Select multiple columns (a DataFrame)
small_table = df[["Product", "Price"]]

# Filter rows: keep sales with at least 10 units
large_orders = df[df["Units"] >= 10]

# Create a calculated column
df["Revenue"] = df["Units"] * df["Price"]

# Summary statistics
print(df["Price"].mean())
print(df["Units"].sum())

# Group rows by a category and aggregate
# Example assumes a "Region" column exists:
# print(df.groupby("Region")["Revenue"].sum())
```

A useful distinction:

- `df["Price"]` selects one column and returns a **Series**.
- `df[["Price"]]` selects a one-column **DataFrame**.
- `df[df["Units"] >= 10]` filters rows and returns a DataFrame.

### 16.5 Converting Between DataFrames and Python Lists

Pandas and Python lists can work together. Convert only when a task or another function needs a list:

```python
# DataFrame column -> Python list
price_list = df["Price"].tolist()

# DataFrame rows -> list of lists (values only)
rows = df.values.tolist()

# DataFrame -> list of dictionaries (one dictionary per row)
records = df.to_dict(orient="records")
```

The reverse direction is also possible:

```python
# A list of dictionaries -> DataFrame
records = [
    {"Product": "Laptop", "Units": 5},
    {"Product": "Mouse", "Units": 20}
]
df = pd.DataFrame(records)
```

### 16.6 When Should You Use Each?

| Need                                          | Good starting point               |
| :-------------------------------------------- | :-------------------------------- |
| Store a small ordered sequence                | Python list                       |
| Store one row with named fields               | Python dictionary                 |
| Read and analyse a CSV table                  | `pd.read_csv()` and a DataFrame |
| Filter rows or calculate columns              | DataFrame operations              |
| Pass values to a function that expects a list | `.tolist()`                     |
| Build a DataFrame from existing Python data   | `pd.DataFrame(...)`             |
| Process a CSV too large to load all at once   | `pd.read_csv(..., chunksize=N)` |

**Important:** A DataFrame is not simply a list with extra features. It is a labelled tabular data structure with its own index, columns, data types and operations. Use lists for general-purpose sequences; use DataFrames when your data naturally has rows and columns and you want to analyse or transform it efficiently.

### 16.7 Is a DataFrame Iterable?

Yes. A DataFrame is iterable, but it is not itself an iterator.

Iterating over a DataFrame directly produces its column labels:

```python
df = pd.DataFrame({
    "Country": ["Portugal", "Spain"],
    "Population": [1000, 2000]
})

for item in df:
    print(item)
```

Output:

```text
Country
Population
```

This means `iter(df)` creates an iterator over the column names. However, `next(df)` does not work because the DataFrame itself is not an iterator.

### 16.8 Iterating Over DataFrame Rows

To iterate over rows, use a row-iteration method such as `.iterrows()` or `.itertuples()`:

```python
for index, row in df.iterrows():
    print(index, row["Country"], row["Population"])

for row in df.itertuples(index=False):
    print(row.Country, row.Population)
```

For many data transformations, Pandas vectorised operations are preferable to manually looping over rows. Use row iteration when a task genuinely requires row-by-row Python logic.

---

## 17. Memory-Efficient Stream & Chunk Processing

### 17.1 The Out-of-Memory Problem

When datasets exceed available RAM, attempting an eager full-file read (e.g., standard `pd.read_csv("giant_file.csv")`) can crash the process with an `OutOfMemoryError`.

### 17.2 Pandas `chunksize`: Turning Files into Iterators

Passing the `chunksize` parameter to `pd.read_csv()` alters its return type:

* **Without `chunksize`:** Returns a single eager `DataFrame` holding all rows in memory.
* **With `chunksize=N`:** Returns a lazy `TextFileReader` iterator. It loads only $N$ rows into memory at any given moment.

```python
# Returns an iterator, not a DataFrame:
reader = pd.read_csv("sales_stream.csv", chunksize=25)
print(type(reader))  # <class 'pandas.io.parsers.readers.TextFileReader'>

# Consumable via the standard iteration protocol:
first_chunk = next(reader)  # First 25 rows
print(type(first_chunk))    # pandas.core.frame.DataFrame
```

The reader supplies one DataFrame chunk each time it is advanced. A chunk is an ordinary DataFrame; the reader is the object that manages access to the successive chunks.

### 17.3 Generators and Pandas Chunking

```python
import pandas as pd

chunks = pd.read_csv("sales.csv", chunksize=1000)

for chunk in chunks:
    print(chunk.shape)
    # Process this DataFrame chunk before moving to the next
```

With `chunksize`, pandas returns a `TextFileReader` that yields DataFrame chunks. It is an iterator, not itself a generator object, but it follows the same on-demand iteration pattern.

### 17.4 Combining Chunks into One DataFrame

You can combine all chunks into one DataFrame with `pd.concat()`:

```python
reader = pd.read_csv("sales.csv", chunksize=1000)
combined_df = pd.concat(reader, ignore_index=True)
```

This consumes the reader and combines its DataFrame chunks vertically. It is important to understand the trade-off: once all chunks are combined, the complete result is held in memory. Chunking is most memory-efficient when each chunk is processed and only the necessary result (for example, a count or running total) is retained.

If you have already called `next(reader)`, that first chunk has been consumed. Concatenating the reader afterwards combines only the remaining chunks unless you also include the first chunk:

```python
reader = pd.read_csv("sales.csv", chunksize=1000)
first_chunk = next(reader)
remaining_df = pd.concat(reader, ignore_index=True)
combined_df = pd.concat([first_chunk, remaining_df], ignore_index=True)
```

For a fresh reader, the simpler `pd.concat(reader, ignore_index=True)` is usually enough.

### 17.5 Keep These Object Types Separate

| Object / expression                          | What it is                     | What iteration provides                                           |
| :------------------------------------------- | :----------------------------- | :---------------------------------------------------------------- |
| `pd.read_csv("sales.csv")`                 | DataFrame                      | Column labels if iterated directly                                |
| `pd.read_csv("sales.csv", chunksize=1000)` | TextFileReader iterator        | DataFrame chunks                                                  |
| `next(reader)`                             | One DataFrame chunk            | The chunk's rows/columns according to normal DataFrame operations |
| `iter(df)`                                 | Iterator made from a DataFrame | Column labels                                                     |
| `df.iterrows()`                            | Row iterator                   | Index and row Series pairs                                        |
| `df.itertuples()`                          | Row iterator                   | Row values as named tuples by default                             |

**Mental model:** A DataFrame is a table you can loop over (by default, its column names). A chunk reader is a conveyor belt that supplies a sequence of DataFrames. They are both iterable, but they are different kinds of objects.

### 17.6 The Stream Aggregation Architecture

To process infinite or massive streams, combine chunk iteration with accumulators and comprehensions:

```python
total_global_revenue = 0.0

for chunk in pd.read_csv("sales_stream.csv", chunksize=30):
    # 1. Row-level calculation via zip() and comprehension
    chunk_revenues = [
        u * p * (1 - d)
        for u, p, d in zip(chunk["units"], chunk["unit_price"], chunk["discount"])
    ]
    # 2. Accumulate chunk total into global running total
    total_global_revenue += sum(chunk_revenues)
```

| Component                         | Role                               | Memory Footprint                   |
| :-------------------------------- | :--------------------------------- | :--------------------------------- |
| `pd.read_csv(..., chunksize=N)` | Stream producer (Iterator)         | Only $N$ rows in RAM at any time |
| `zip(col1, col2, ...)`          | Parallel generator yielding tuples | $O(1)$ memory generator          |
| `[expr for ... in zip(...)]`    | Fast row-wise math                 | Evaluated and summed per chunk     |
| `total_global_revenue`          | Global accumulator                 | Single float value                 |

### 17.7 Architectural Trade-off: Comprehensions vs. Streaming Accumulators

A frequent question in data engineering: *Could we replace the manual loop in Task 5.2 with a dictionary comprehension?*

#### The Mental Model: "Building a New Ledger" vs. "Updating an Ongoing Ledger"

* **A Comprehension (`{k: v for ...}`) builds a brand-new object from scratch in a single shot.** It has no persistent memory across iterations.
* **Chunk processing delivers data in batches over time** (like separate delivery trucks).

If a comprehension is placed inside a chunk loop:

```python
for chunk in pd.read_csv("sales_stream.csv", chunksize=20):
    # ❌ FLAW: Creates a brand-new dictionary on every chunk!
    # When Chunk 2 arrives, it completely overwrites Chunk 1's results!
    chunk_counts = {reg: ... for reg in chunk["region"]}
```

#### Decision Matrix: When to Use Which?

| Tool                                                        | Architectural Purpose                 | Scope / Memory Requirement                                               | Typical Use Case                                                                 |
| :---------------------------------------------------------- | :------------------------------------ | :----------------------------------------------------------------------- | :------------------------------------------------------------------------------- |
| **Comprehension** (`{...}`, `[...]`)              | **One-Shot Transformation**     | Eager / In-Memory: Requires the entire sequence to be available at once. | Inverting a map (Ex 4.2), calculating rows within a single chunk (Ex 5.3).       |
| **Streaming Loop + Accumulator** (`d = {}` outside) | **Stateful Batch Accumulation** | Lazy / Chunked: Keeps a running tally across discrete stream chunks.     | Aggregating frequencies or financial totals across massive CSV streams (Ex 5.2). |

> [!NOTE]
> **Summary Rule:** Use comprehensions *inside* a chunk to transform row-level data quickly. Use an outside accumulator *around* the chunk loop to maintain state across the entire stream.

---

# Part 7 — Classes, Context Managers & Decorators

## 18. Classes, `self` & Properties

This chapter explains how to define a class, create instances, store instance data, and expose a calculated value through a property. Chapter 19 applies the same ideas to the `WeightEntry` dataclass example.

### 18.1 Class vs. Instance (Cookie Cutter vs. Cookie)

* **Class (The Blueprint / Cookie Cutter):** The template that defines what kind of data and buttons an object will have. Built-in types like `int`, `str`, and `list` are all classes (`<class 'list'>`). You can also define custom classes with the `class` keyword.
* **Instance (The Actual Cookie):** The concrete object created in memory from that template.
  * *Example:* The template is `list`. When you write `fruits = ["apple", "banana"]`, `fruits` is a specific **instance** of the `list` class.

### 18.2 Define a Normal Class

A class is a blueprint for creating objects. Use the `class` keyword, followed by the class name and a colon. Indented code belongs to the class.

```python
class Penguin:
    pass
```

`pass` is a placeholder that means "do nothing for now". It allows you to define an empty class while learning the syntax.

### 18.3 The Initialiser: `__init__()`

A normal class often defines an `__init__()` method. Python calls this method automatically when you create an instance.

```python
class Penguin:
    def __init__(self, species, body_mass):
        self.species = species
        self.body_mass = body_mass

penguin = Penguin("Gentoo", 5000)

print(penguin.species)    # Gentoo
print(penguin.body_mass)  # 5000
```

Breakdown:
- `__init__` is the initialiser method that runs when a new instance is created.
- `self` refers to the new instance being initialised.
- `species` and `body_mass` are parameters receiving the values supplied when creating the instance.
- `self.species = species` stores the received value as an attribute on that particular instance.
- `Penguin("Gentoo", 5000)` creates an instance and supplies the two values.

The left side of each assignment (`self.species`) is the instance attribute. The right side (`species`) is the parameter passed into `__init__`.

### 18.4 Why Use `self`?

Each instance has its own data:

```python
penguin_1 = Penguin("Gentoo", 5000)
penguin_2 = Penguin("Adelie", 4000)

print(penguin_1.species, penguin_1.body_mass)
print(penguin_2.species, penguin_2.body_mass)
```

Output:

```text
Gentoo 5000
Adelie 4000
```

Inside an instance method, `self` lets the code refer to the current instance. When you call `penguin_1.some_method()`, Python supplies `penguin_1` as the first argument automatically. You normally write `self` as the first parameter in the method definition, but you do not pass it manually when calling the method.

### 18.5 Add a Normal Instance Method

A method is a function defined inside a class. It can use `self` to work with that instance's attributes.

```python
class Penguin:
    def __init__(self, species, body_mass):
        self.species = species
        self.body_mass = body_mass

    def describe(self):
        return f"{self.species} weighs {self.body_mass} grams"

penguin = Penguin("Gentoo", 5000)

print(penguin.describe())
```

Output:

```text
Gentoo weighs 5000 grams
```

A normal method is called with parentheses: `penguin.describe()`.

### 18.6 Add a Property with `@property`

A property lets you access a method like an attribute. It is useful when a value can be calculated from other attributes and does not need to be stored separately.

```python
class Penguin:
    def __init__(self, species, body_mass, flipper_length):
        self.species = species
        self.body_mass = body_mass
        self.flipper_length = flipper_length

    @property
    def mass_to_flipper_length_ratio(self):
        return self.body_mass / self.flipper_length

penguin = Penguin("Gentoo", 5000, 220)

print(penguin.mass_to_flipper_length_ratio)
```

Output:

```text
22.727272727272727
```

Understand the important syntax:
- `@property` is a decorator placed immediately above the method definition.
- The method still has `self` as its first parameter.
- The method calculates and returns a value using the current instance's attributes.
- When accessing the property, write `penguin.mass_to_flipper_length_ratio` **without parentheses**.
- Python runs the property getter behind the scenes and returns the calculated result.

Compare a normal method with a property:

```python
penguin.describe()                     # Normal method: parentheses
penguin.mass_to_flipper_length_ratio   # Property: no parentheses
```

The property looks like an attribute when you read it, but its value is produced by a method.

### 18.7 Why Use a Property Instead of a Normal Method?

Both can calculate the same result:

```python
class Penguin:
    def __init__(self, body_mass, flipper_length):
        self.body_mass = body_mass
        self.flipper_length = flipper_length

    def calculate_ratio(self):
        return self.body_mass / self.flipper_length

    @property
    def ratio(self):
        return self.body_mass / self.flipper_length

penguin = Penguin(5000, 220)

print(penguin.calculate_ratio())  # Method call
print(penguin.ratio)              # Property access
```

A property is useful when the calculated value should be presented as an attribute. A normal method is often clearer when the operation represents an action or requires arguments.

A property getter is calculated when accessed; it is not a stored value that automatically updates itself. Because it reads the current instance attributes, changing those attributes changes the next calculated result.

### 18.8 Property Setters: Validating New Values

A plain `@property` (§18.6) only controls **reading** a value. A **setter** controls **assigning** one. Think of it as a bouncer at the door of an attribute: every new value must pass the check before it is stored.

```python
class Player:
    def __init__(self, name, score):
        self.name = name
        self.score = score          # Goes through the setter below, so it is validated too

    @property
    def score(self):                # Getter: runs on  player.score
        return self._score

    @score.setter
    def score(self, value):         # Setter: runs on  player.score = value
        if value < 0:
            raise ValueError("Score cannot be negative")
        self._score = value

player = Player("Ana", 10)
player.score = 25        # Setter runs and stores 25 in _score
print(player.score)      # 25
# player.score = -5      # ValueError: Score cannot be negative
```

Anatomy:

- The getter (`@property`) and the setter (`@score.setter`) are two methods with the **same name** (`score`).
- The real value is stored in `_score`. The leading underscore is a convention meaning "internal; please do not touch directly". Python does not enforce it.
- The getter must return `self._score`, **not** `self.score`. Reading `self.score` would call the property again, which calls itself forever (`RecursionError`).
- Assigning `self.score = score` in `__init__` means even newly created objects are validated.
- A property **without** a setter is read-only: assigning to it raises `AttributeError` (`property ... has no setter`).

### 18.9 Class Attributes, `@classmethod` and `@staticmethod`

#### Class Attributes: The Shared Whiteboard

**Instance attributes** are like each student's own notebook: every object has its own copy. A **class attribute** is like the classroom whiteboard: one value, shared by every instance.

```python
class Dog:
    species = "Canis familiaris"     # Class attribute: written in the class body, shared

    def __init__(self, name):
        self.name = name             # Instance attribute: each dog's own

rex = Dog("Rex")
fido = Dog("Fido")
print(rex.species, fido.species)     # Canis familiaris Canis familiaris
```

**Lookup rule:** for `rex.species`, Python checks the instance first, then the class.

**Pitfall (shadowing):** `rex.species = "Wolf"` does **not** change the whiteboard. It writes on Rex's notebook, creating an instance attribute that hides the class value for Rex only; `fido.species` is unchanged. For the same reason, `self.count += 1` creates an instance attribute. To update a shared counter, write `Dog.count += 1`.

(For how dataclass fields interact with class attributes, see §19.4.)

#### The Three Kinds of Methods

| Kind | Decorator | First parameter | Automatically receives | Typical use |
| :--- | :--- | :--- | :--- | :--- |
| Instance method | none | `self` | The instance | Work with one object's data |
| Class method | `@classmethod` | `cls` | The class | Alternative constructors, shared settings |
| Static method | `@staticmethod` | none | Nothing | A helper that belongs with the class but needs no object data |

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit):       # Alternative constructor
        return cls((fahrenheit - 32) * 5 / 9)   # cls(...) works like Temperature(...)

    @staticmethod
    def is_freezing(celsius):                   # No self, no cls
        return celsius <= 0

body = Temperature.from_fahrenheit(98.6)
print(round(body.celsius, 1))           # 37.0
print(Temperature.is_freezing(-3))      # True
```

**Why `cls` instead of writing `Temperature` inside the method?** If a subclass (§18.11) calls the class method, `cls` is the subclass, so the method builds the right kind of object.

### 18.10 Dunder Methods: Teaching Your Objects Python's Built-in Moves

"Dunder" is short for **d**ouble **under**score (`__init__`, `__str__`, …). Dunder methods are hooks: Python calls them **automatically** when you use built-in syntax on your object. You define them; you almost never call them yourself.

| You write | Python actually calls |
| :--- | :--- |
| `Song("Yellow", "Coldplay")` | `__init__` |
| `print(obj)`, `str(obj)`, `f"{obj}"` | `__str__` (falls back to `__repr__` if missing) |
| `repr(obj)`, the interactive shell, items inside a list | `__repr__` |
| `a == b` | `a.__eq__(b)` |
| `len(obj)` | `__len__` |
| `for item in obj:` | `__iter__` |
| `item in obj` | `__contains__` (falls back to iterating) |
| `with obj:` | `__enter__` and `__exit__` (Chapter 20) |

#### Text and Equality: `__repr__`, `__str__`, `__eq__`

```python
class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __repr__(self):                       # For developers: looks like code
        return f"Song({self.title!r}, {self.artist!r})"

    def __str__(self):                        # For users: friendly text
        return f"{self.title} by {self.artist}"

    def __eq__(self, other):                  # Same title and artist means equal
        return self.title == other.title and self.artist == other.artist

song = Song("Yellow", "Coldplay")
print(song)          # Yellow by Coldplay
print(repr(song))    # Song('Yellow', 'Coldplay')
print([song])        # [Song('Yellow', 'Coldplay')]   <- lists show items with __repr__
print(song == Song("Yellow", "Coldplay"))   # True   (equal values)
print(song is Song("Yellow", "Coldplay"))   # False  (two different objects)
```

Syntax notes:

- `!r` inside an f-string uses `repr()` of the value, which is why the strings appear **with quotes**.
- Without `__repr__` and `__str__`, Python prints something like `<__main__.Song object at 0x7f3a...>`.
- Without `__eq__`, `==` falls back to identity (the same check as `is`; see Chapter 3).

#### Container Behaviour: `__len__` and `__iter__`

```python
class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __iter__(self):
        return iter(self.songs)     # Must return an iterator (Chapter 13)

playlist = Playlist()
playlist.add(Song("Yellow", "Coldplay"))
playlist.add(Song("Halo", "Beyonce"))

print(len(playlist))        # 2
for song in playlist:       # Works thanks to __iter__
    print(song)             # Yellow by Coldplay / Halo by Beyonce
```

**Mental model:** Dunder methods are the sockets that Python's built-in tools plug into. Implement the socket (`__len__`), and the tool (`len()`) works with your object.

### 18.11 Inheritance and `super()`

Think of a family recipe. A child recipe starts from the parent recipe and then adds an ingredient or changes one step, without rewriting the whole recipe.

```python
class Pet:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} says {self.speak()}"

class Dog(Pet):                          # Dog inherits everything from Pet
    def speak(self):                     # Override: replace the parent's version
        return "Woof"

class Cat(Pet):
    def __init__(self, name, indoor):
        super().__init__(name)           # Let Pet set up name
        self.indoor = indoor             # Then add Cat's own attribute

    def speak(self):
        return "Meow"

for pet in [Dog("Rex"), Cat("Tom", indoor=True)]:
    print(pet.describe())
# Rex says Woof
# Tom says Meow
```

Anatomy:

- `class Dog(Pet):` — the parentheses name the **parent** (also called the base class or superclass).
- `Dog` defines no `__init__` or `describe`, so it uses `Pet`'s versions automatically.
- **Overriding** means defining a method with the same name in the child; the child's version wins.
- `super()` gives access to the parent's version. Call `super().__init__(...)` when a child adds its own attributes, so the parent's setup is not copied by hand.
- `describe()` calls `self.speak()`, which runs the version belonging to the actual object. The same method call behaves differently depending on the object: this is **polymorphism**.

To **extend** a parent method instead of replacing it, call the parent version and build on its result:

```python
class Puppy(Dog):
    def speak(self):
        return super().speak() + "!"     # Reuse Dog's result, then add to it

print(Puppy("Bolt").describe())          # Bolt says Woof!
```

Checking types:

| Expression | Result | Why |
| :--- | :--- | :--- |
| `isinstance(Dog("Rex"), Dog)` | `True` | It is a Dog |
| `isinstance(Dog("Rex"), Pet)` | `True` | A Dog **is a** Pet |
| `isinstance(Dog("Rex"), Cat)` | `False` | Dogs are not Cats |
| `issubclass(Cat, Pet)` | `True` | `Cat` inherits from `Pet` |

Every class ultimately inherits from Python's built-in `object`. That is where the default `__repr__` (the memory-address text) and the default `__eq__` (identity) come from.

**Mental model:** A child class is "the parent, plus or minus some changes". Inherit what stays the same, override what differs, and use `super()` to reuse the parent's work instead of copying it.


---

## 19. Dataclasses & `namedtuple`

### 19.1 What Is a Dataclass?

A dataclass is a convenient way to define classes that mainly store data. Import the decorator from the standard-library `dataclasses` module:

```python
from dataclasses import dataclass

@dataclass
class WeightEntry:
    species: str
    flipper_length: int
    body_mass: int
    sex: str
```

The annotations describe the fields and their expected types. The `@dataclass` decorator automatically generates common methods, including an initialiser (`__init__`) that accepts those fields in order.

You can create instances without writing the `__init__` method yourself:

```python
entry = WeightEntry("Gentoo", 220, 5000, "MALE")

print(entry.species)
print(entry.body_mass)
```

`WeightEntry` is the class (the blueprint). Creating an object calls the generated initializer and stores values on that particular instance.

A dataclass can also contain methods and properties, just like a normal class:

```python
from dataclasses import dataclass

@dataclass
class WeightEntry:
    species: str
    flipper_length: int
    body_mass: int
    sex: str

    @property
    def mass_to_flipper_length_ratio(self):
        return self.body_mass / self.flipper_length

entry = WeightEntry("Gentoo", 220, 5000, "MALE")
print(entry.mass_to_flipper_length_ratio)
```

The dataclass decorator generates the data initialisation, while the property defines a calculated value.

### 19.2 Normal Class vs. Dataclass

| Feature | Normal class | Dataclass |
| :--- | :--- | :--- |
| Define class | `class Penguin:` | `@dataclass` above `class Penguin:` |
| Declare data fields | Usually assign them in `__init__` | Use annotated class fields |
| Initialiser | Usually write `__init__` yourself | Generated automatically by default |
| Instance methods | Supported | Supported |
| `@property` | Supported | Supported |
| Best suited for | Objects with custom setup or behaviour | Objects primarily designed to store data |

**Mental model:** A class is the blueprint. An instance is one object made from that blueprint. `__init__` sets up its initial data. `self` means the current instance. A method performs an operation, while a `@property` exposes a calculated value using attribute-style access. A dataclass automates common data-class boilerplate but still supports methods and properties.

### 19.3 How `self` Works Inside the `WeightEntry` Property

`self` is the conventional name for the first method parameter. Take the `mass_to_flipper_length_ratio` property of the `WeightEntry` dataclass above. When you evaluate:

```python
penguin.mass_to_flipper_length_ratio
```

Python binds that property to the `penguin` instance. Inside the getter, `self` refers to that same penguin. Conceptually, the calculation uses:

```python
penguin.body_mass / penguin.flipper_length
```

For another instance, `self` refers to that other instance and uses its measurements.

### 19.4 Class Attributes vs. Instance Attributes

For how class attributes work in ordinary classes, see §18.9. This section covers the dataclass-specific behaviour.

Compare these two forms:

- `WeightEntry.body_mass` accesses an attribute on the class itself.
- `penguin.body_mass` accesses an attribute on a particular instance.

In the screenshot's dataclass, fields are declared with annotations and no defaults:

```python
@dataclass
class WeightEntry:
    body_mass: int
    flipper_length: int
```

For dataclass fields without defaults, the dataclass machinery removes the field attributes from the class namespace. Therefore, `WeightEntry.body_mass` normally raises `AttributeError`. The values are stored on instances after construction.

### 19.5 Why Might Class-Level Access Have Worked in Another Example?

If fields have default values, those defaults remain available as class attributes:

```python
@dataclass
class WeightEntry:
    body_mass: int = 5000
    flipper_length: int = 220

print(WeightEntry.body_mass)       # 5000
print(WeightEntry.flipper_length)  # 220
```

But these are class defaults. Instances can hold different values:

```python
penguin_1 = WeightEntry(5000, 220)
penguin_2 = WeightEntry(4000, 180)

print(WeightEntry.body_mass)  # 5000 (class default)
print(penguin_1.body_mass)    # 5000 (instance value)
print(penguin_2.body_mass)    # 4000 (instance value)
```

Using `WeightEntry.body_mass / WeightEntry.flipper_length` inside an instance property would use the class-level defaults, not the measurements of the current penguin. That would produce incorrect results whenever an instance has different measurements.

### 19.6 Correct Pattern for the WeightEntry Exercise

Use `self` for data belonging to the current instance, exactly as the property in the first `WeightEntry` example does (`return self.body_mass / self.flipper_length`). Then each entry calculates its own ratio:

```python
penguin_1 = WeightEntry("Gentoo", 220, 5000, "MALE")
penguin_2 = WeightEntry("Adelie", 180, 4000, "FEMALE")

print(penguin_1.mass_to_flipper_length_ratio)
print(penguin_2.mass_to_flipper_length_ratio)
```

**Mental model:** The class describes the structure. Each instance holds its own data. Inside an instance method, `self` means "this particular object". Use `self.field` when a calculation must use the current object's values.

### 19.7 Dataclass Extras: Mutable Defaults, `__post_init__` and `frozen`

#### The Mutable Default Trap: `field(default_factory=...)`

```python
from dataclasses import dataclass, field

@dataclass
class ShoppingList:
    owner: str
    items: list = field(default_factory=list)   # A NEW empty list for every instance

ana = ShoppingList("Ana")
ben = ShoppingList("Ben")
ana.items.append("milk")
print(ben.items)   # []  (Ben's list is separate)
```

Why not `items: list = []`? A single default list would be **shared by every instance**: add milk to Ana's list and it would appear on Ben's too. Dataclasses refuse it with `ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory`.

`default_factory=list` means "call `list()` each time an instance is created, to make a fresh empty list". The same applies to `dict` and `set`.

> [!WARNING]
> **The same trap exists in ordinary classes and functions, silently.** `def __init__(self, items=[]):` is allowed, but the one list is created once and shared by every call. The safe pattern is:
>
> ```python
> def __init__(self, items=None):
>     self.items = items if items is not None else []
> ```

#### Validation and Derived Values: `__post_init__`

The generated `__init__` only stores values. `__post_init__` runs **right after** it, so you can check or calculate things:

```python
@dataclass
class Item:
    name: str
    quantity: int = 1

    def __post_init__(self):            # Runs automatically after the generated __init__
        if self.quantity < 1:
            raise ValueError("Quantity must be at least 1")

Item("Apples", 3)       # Fine
# Item("Apples", 0)     # ValueError: Quantity must be at least 1
```

#### Unchangeable Records: `frozen=True`

```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int

p = Point(2, 3)
# p.x = 10   # FrozenInstanceError: cannot assign to field 'x'

board = {Point(0, 0): "King", Point(1, 0): "Queen"}   # Frozen points can be dictionary keys
print(board[Point(0, 0)])   # King
```

A frozen dataclass cannot be changed after creation, which makes it safe to use as a dictionary key or set member (like a fixed game-board coordinate).

| Option | What it gives you |
| :--- | :--- |
| `field(default_factory=list)` | A fresh mutable default for each instance |
| `def __post_init__(self):` | Validation or calculated fields after creation |
| `@dataclass(frozen=True)` | Read-only instances that can be dictionary keys |

### 19.8 `namedtuple`: A Factory That Creates a Tuple Class

A regular tuple uses positions:

```python
person = ("Xavier", 24, "Portugal")
print(person[0])  # Xavier
```

With `namedtuple`, you create a tuple subclass whose fields have names:

```python
from collections import namedtuple

Person = namedtuple("Person", ["name", "age", "country"])
person = Person("Xavier", 24, "Portugal")

print(person.name)
print(person.age)
print(person.country)
print(person[0])
```

Output:

```text
Xavier
24
Portugal
Xavier
```

There are two stages:
1. `namedtuple("Person", ["name", "age", "country"])` creates a new class called `Person`.
2. `Person("Xavier", 24, "Portugal")` creates an instance of that class.

A named tuple is still tuple-like: it is ordered, supports indexing and unpacking, and is immutable (its fields cannot be reassigned after creation).

### 19.9 Class, Instance, Factory Function, and Method

Compare these expressions:

```python
Counter(countries)                  # Create a Counter instance
defaultdict(int)                    # Create a defaultdict instance
Person = namedtuple("Person", ...)  # Create a new class
person = Person("Xavier", 24, "Portugal")  # Create an instance
country_counts.most_common(2)      # Call an instance method
```

A class can be called with parentheses to create an instance. That does not make the class a function. A factory function such as `namedtuple()` is a function whose job is to create and return a class.

| Name | Kind | What it provides |
| :--- | :--- | :--- |
| `defaultdict` | Class | Dictionary with automatic defaults for missing-key access |
| `Counter` | Class | Dictionary-like frequency counter |
| `namedtuple` | Factory function | Creates a tuple subclass with named fields |

**Mental model:** These are specialised data containers from Python's `collections` module. `defaultdict` simplifies missing-key defaults, `Counter` simplifies frequency counting, and `namedtuple` creates tuple records whose fields can be accessed by name.

---

## 20. Context Managers: Guaranteed Setup and Cleanup

### 20.1 The Mental Model: A Hotel Room Key

Staying in a hotel has three stages: **check in** (setup), **stay** (your code), and **check out** (cleanup). A context manager is the receptionist who guarantees that check-out happens, even if something goes wrong during your stay. The `with` statement is how you ask for that guarantee. You have already used one: `with open(...)` (Chapter 15).

Without `with`, cleanup can be skipped:

```python
file = open("notes.txt", "w")
file.write("Hello")      # If this line raises an error...
file.close()             # ...this line never runs, and the file stays open
```

The safe manual version uses `try / finally` (Chapter 2):

```python
file = open("notes.txt", "w")
try:
    file.write("Hello")
finally:
    file.close()         # Always runs
```

`with` is the tidy, built-in way to get the same guarantee:

```python
with open("notes.txt", "w") as file:
    file.write("Hello")  # The file closes automatically, error or not
```

### 20.2 What `with` Does, Step by Step

```python
with EXPRESSION as name:
    BODY
```

1. Python evaluates `EXPRESSION`, which must produce a **context manager** object.
2. It calls the object's `__enter__()` method. **Whatever `__enter__` returns is bound to `name`.**
3. It runs `BODY`.
4. It calls the object's `__exit__(exc_type, exc_value, traceback)` method, **always**, whether or not `BODY` raised an error.
5. If an error happened and `__exit__` returned `True`, the error is silenced. Otherwise, it continues upward as normal.

### 20.3 Class-Based Context Managers: `__enter__` and `__exit__`

Any class with these two dunder methods (§18.10) is a context manager.

```python
class Lights:
    def __enter__(self):
        print("Lights on")          # Setup
        return self                 # Becomes the "as" variable (if one is used)

    def __exit__(self, exc_type, exc_value, traceback):
        print("Lights off")         # Cleanup: always runs
        return False                # Do not hide errors

with Lights():
    print("Reading a book")
```

Output:

```text
Lights on
Reading a book
Lights off
```

The three `__exit__` parameters describe any error that happened inside the block:

| Parameter | No error in the block | An error in the block |
| :--- | :--- | :--- |
| `exc_type` | `None` | The exception class, e.g. `<class 'ValueError'>` |
| `exc_value` | `None` | The exception object (holds the message) |
| `traceback` | `None` | Details of where the error happened |

Cleanup runs **before** the error reaches your `except` block:

```python
try:
    with Lights():
        raise ValueError("Power cut")
except ValueError as err:
    print("Handled:", err)
```

```text
Lights on
Lights off
Handled: Power cut
```

**Return value of `__exit__`:** returning `True` swallows the error (rarely what you want). Returning `False` or `None` lets it continue upward.

### 20.4 What Does `as` Receive?

`as` receives **whatever `__enter__` returns**, which is not necessarily the context manager itself. `open()` works with `as file` because a file object's `__enter__` returns the file object itself. If `__enter__` returns nothing, `as` receives `None`.

```python
class Scoreboard:
    def __enter__(self):
        self.scores = {}
        return self.scores          # "as" receives the dictionary, not the Scoreboard

    def __exit__(self, exc_type, exc_value, traceback):
        print("Final scores:", self.scores)

with Scoreboard() as scores:
    scores["Ana"] = 3
    scores["Ben"] = 5
# Final scores: {'Ana': 3, 'Ben': 5}
```

### 20.5 Generator-Based Context Managers: `@contextmanager`

Writing a whole class just for setup and cleanup can feel heavy. The `@contextmanager` decorator from the `contextlib` module turns a **generator function** (Chapter 14) into a context manager:

- Code **before** `yield` is the setup (the `__enter__` part).
- The value **yielded** is what `as` receives.
- Code **after** `yield` is the cleanup (the `__exit__` part).

```python
from contextlib import contextmanager

@contextmanager
def lights():
    print("Lights on")        # Setup
    try:
        yield                 # The with-block runs here
    finally:
        print("Lights off")   # Cleanup: always runs

with lights():
    print("Reading a book")
```

**Why the `try / finally`?** An error inside the `with` block is raised **at the `yield` line** inside the generator. Without `finally`, the code after `yield` would be skipped, and the cleanup would never happen.

Yielding a value:

```python
@contextmanager
def scoreboard():
    scores = {}
    try:
        yield scores                      # "as" receives this dictionary
    finally:
        print("Final scores:", scores)

with scoreboard() as scores:
    scores["Ana"] = 3
# Final scores: {'Ana': 3}
```

This works because a generator pauses at `yield` (the with-block runs while it is paused) and resumes when the block ends. The `@` syntax itself is explained in Chapter 21.

### 20.6 Several Context Managers in One `with`

```python
with lights(), open("notes.txt", "w") as file:
    file.write("Reading in good light")
```

They are entered left to right and exited in the **reverse** order (right to left), exactly as if you had nested two `with` statements.

### 20.7 Class-Based vs. `@contextmanager`

| | Class-based | `@contextmanager` |
| :--- | :--- | :--- |
| Setup goes in | `__enter__` | The code before `yield` |
| Cleanup goes in | `__exit__` | The code after `yield`, inside `finally` |
| `as` receives | The return value of `__enter__` | The yielded value |
| Error details | Passed to `__exit__` as three arguments | Raised at the `yield` line |
| Best for | Objects that hold state or are reused | Short setup/cleanup recipes |

**Mental model:** A context manager is a guaranteed "before and after". `with` runs the before, runs your block, and always runs the after, even when the block fails.

---

## 21. Decorators: Wrapping Functions with Extra Behaviour

### 21.1 The Mental Model: Gift Wrapping

Wrapping a gift does not change the gift inside; it adds something around it. A **decorator** is a function that receives a function and returns a new function (the **wrapper**) that does extra work before and/or after calling the original.

Decorators are built entirely from two ideas in Chapter 4: functions are objects (§4.9), and inner functions remember outer variables (closures, §4.10).

### 21.2 Building a Decorator Step by Step

```python
def shout(func):                     # 1. Receives the original function
    def wrapper():                   # 2. Defines a new function around it
        result = func()              # 3. Calls the original (remembered via the closure)
        return result.upper() + "!"  # 4. Adds extra behaviour
    return wrapper                   # 5. Returns the new function (not wrapper())

def greet():
    return "hello"

greet = shout(greet)    # Replace greet with the wrapped version
print(greet())          # HELLO!
```

### 21.3 The `@` Syntax Is Just a Shortcut

```python
@shout
def greet():
    return "hello"
```

This means **exactly** `greet = shout(greet)`, performed once, when the function is defined. The decorator runs at definition time; the wrapper runs every time you call `greet()`.

### 21.4 Wrappers That Accept Any Arguments and Return the Result

Two classic bugs:

- A `wrapper()` with no parameters raises `TypeError` as soon as the decorated function needs arguments.
- A wrapper that forgets `return` makes every decorated function return `None`.

The fix uses `*args` and `**kwargs` (§4.4 and §4.7):

```python
def shout(func):
    def wrapper(*args, **kwargs):            # Accept any arguments...
        result = func(*args, **kwargs)       # ...pass them all through...
        return result.upper() + "!"          # ...and return a value
    return wrapper

@shout
def greet(name, greeting="hello"):
    return f"{greeting}, {name}"

print(greet("Ana"))                    # HELLO, ANA!
print(greet("Ben", greeting="hi"))     # HI, BEN!
```

### 21.5 Keeping the Original Name: `functools.wraps`

After decorating, the function's identity has been replaced by the wrapper's:

```python
print(greet.__name__)   # wrapper
```

`functools.wraps` copies the original name, docstring and other details onto the wrapper:

```python
import functools

def shout(func):
    @functools.wraps(func)                   # Copy name, docstring, etc. from func
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper() + "!"
    return wrapper
```

Now `greet.__name__` is `'greet'` and its docstring is kept. Always add it: debugging tools, error messages and other decorators rely on the real name.

The standard template for a decorator:

```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # ... before ...
        result = func(*args, **kwargs)
        # ... after ...
        return result
    return wrapper
```

### 21.6 Decorators with Arguments (Three Layers)

To give a decorator settings, such as `@add_prefix("Note:")`, add one more layer: a function that receives the settings and **returns the actual decorator**.

```python
import functools

def add_prefix(prefix):                      # Layer 1: receives the setting
    def decorator(func):                     # Layer 2: receives the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):        # Layer 3: runs on every call
            return f"{prefix} {func(*args, **kwargs)}"
        return wrapper
    return decorator

@add_prefix("Note:")
def status():
    return "Server running"

print(status())    # Note: Server running
```

How it reads: `add_prefix("Note:")` runs **first** and returns `decorator`; then `decorator` wraps `status`. In one line: `status = add_prefix("Note:")(status)`.

| Layer | Receives | Returns |
| :--- | :--- | :--- |
| `add_prefix(prefix)` | The setting | `decorator` |
| `decorator(func)` | The function to wrap | `wrapper` |
| `wrapper(*args, **kwargs)` | The call's arguments | The final result |

### 21.7 Stacking Decorators

```python
@shout                  # Applied second (the outer wrapper)
@add_prefix("Note:")    # Applied first (closest to the function)
def status():
    return "Server running"

print(status())   # NOTE: SERVER RUNNING!
```

This is `status = shout(add_prefix("Note:")(status))`. If you swap the two lines, the prefix is added **after** shouting, so the output becomes `Note: SERVER RUNNING!`.

- Decorators are **applied bottom-up**: the one closest to `def` wraps first.
- When called, the **outermost** wrapper runs first.

### 21.8 Decorating Methods

Decorators work on methods without changes: `self` is just the first positional argument, so `*args` carries it through.

```python
class Robot:
    @shout
    def greet(self):
        return "beep boop"

print(Robot().greet())   # BEEP BOOP!
```

### 21.9 You Have Already Used Decorators

| Decorator | What it does for you | Where in the notes |
| :--- | :--- | :--- |
| `@property` / `@name.setter` | Turns methods into attribute-style access | §18.6, §18.8 |
| `@classmethod` / `@staticmethod` | Changes what the method receives automatically | §18.9 |
| `@dataclass` | Writes `__init__`, `__repr__` and `__eq__` (it decorates a **class**) | Chapter 19 |
| `@contextmanager` | Turns a generator function into a context manager | §20.5 |
| `@functools.wraps(func)` | Copies the original function's identity onto a wrapper | §21.5 |

**Mental model:** A decorator takes a function and hands back an upgraded version. `@decorator` above `def` is shorthand for `func = decorator(func)`. Inside, it is always the same pattern: a wrapper closure that remembers `func` and calls it with `*args, **kwargs`.
