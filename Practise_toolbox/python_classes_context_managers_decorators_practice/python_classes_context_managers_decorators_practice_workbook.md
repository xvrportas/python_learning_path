# Python Practice Workbook — Classes, Context Managers & Decorators

This workbook practises three connected topics: building your own **classes**, writing **context managers** (the objects behind `with`), and writing **decorators** (the functions behind `@`). It follows the same task-based format as the Data Science Toolbox workbooks.

**Topics covered:** classes, `__init__` and `self`, instance vs. class attributes, `@classmethod` and `@staticmethod`, dunder methods (`__str__`, `__repr__`, `__eq__`, `__len__`, `__iter__`), inheritance and `super()`, `@property` with setters, dataclasses, class-based context managers (`__enter__` / `__exit__`), `@contextmanager`, functions as objects, closures and `nonlocal`, decorators, `functools.wraps`, decorators with arguments, and stacking decorators.

**Why this order?**

| Part | Topic | Builds on |
| :--- | :--- | :--- |
| A | Classes (Ex 1–6) | Functions, dictionaries, `notes.md` Chapters 18–19 |
| B | Context managers (Ex 7–8) | Dunder methods from Part A, `with` and generators (`yield`) |
| C | Decorators (Ex 9–11) | Functions as objects and closures; explains the `@` you used in Parts A–B |
| D | Capstone (Ex 12) | Everything above |

**How to use this workbook**

- Work through the exercises in order. Each one builds on earlier concepts.
- Write your answers in `exe_1.py`, `exe_2.py`, … in this folder, one file per exercise.
- Try each task before reading its hints. The code templates are intentionally incomplete.
- Each exercise ends with a **Self-Check** so you can verify your results without seeing a solution.
- The theory for every exercise is in `notes.md`: closures in §4.9–4.10, classes in Chapters 18–19, context managers in Chapter 20, and decorators in Chapter 21.

---

## Setup & Sample Data Generation

Run `set_up.py` once from this folder. It creates `products.csv`, used in Exercises 2 and 12.

```bash
python set_up.py
```

Expected output:

```text
Setup complete: products.csv created.
```

`products.csv` contains:

```text
name,price,stock
Espresso,1.2,50
Latte,3.5,20
Cappuccino,3.2,25
Croissant,2.1,0
Muffin,2.8,12
```

---

# Part A — Classes

## Exercise 1: Classes, `__init__`, `self` and Instance Methods

### Context

A class is a blueprint; each instance is one object built from it, carrying its own data. In this exercise you build a `Product` class for a coffee shop and confirm that every instance keeps its own state.

### Tasks

1. **Task 1.1 — Define the class**

   - Define a class `Product` whose `__init__` receives `name`, `price` and `stock` and stores each one as an instance attribute.
   - Create `latte = Product("Latte", 3.50, 20)` and `croissant = Product("Croissant", 2.10, 0)`.
   - Print each product's three attributes.
2. **Task 1.2 — A method that answers a question**

   - Add a method `is_in_stock()` that returns `True` when stock is above zero, otherwise `False`.
   - Call it on both products.
3. **Task 1.3 — A method that changes state**

   - Add a method `sell(quantity)`.
   - If there is enough stock, reduce `stock` by `quantity`.
   - Otherwise, print `Not enough <name> in stock` and leave the stock unchanged.
   - Sell 5 lattes, then try to sell 1 croissant. Print both stocks afterwards.
4. **Task 1.4 — Explain `self`**

   - In a comment, explain what `self` refers to when you call `latte.sell(5)`.
   - Try calling `Product.sell(5)` (on the class, not an instance). Read the error message and explain it in a comment.

### Hints

- Every method's first parameter is `self`, but you never pass it yourself when calling `latte.sell(5)`.
- `self.stock` means "the stock of *this particular* product".
- A method that answers a yes/no question can return a comparison directly.

### Code Template

```python
# EXERCISE 1 WORKSPACE

# Task 1.1
# TODO: Define Product with __init__(self, name, price, stock)

# Task 1.2
# TODO: Add is_in_stock()

# Task 1.3
# TODO: Add sell(quantity) with a stock check

# Task 1.4
# TODO: Explain self, then try Product.sell(5) and explain the error
```

### Self-Check

- `latte.is_in_stock()` → `True`; `croissant.is_in_stock()` → `False`
- After Task 1.3: latte stock is `15`, croissant stock is still `0`, and `Not enough Croissant in stock` was printed.

---

## Exercise 2: Class Attributes, `@classmethod` and `@staticmethod`

### Context

Some data belongs to **every** product (a shared tax rate), not to one product. Some methods need the **class** (to build new instances), and some need neither the class nor an instance. This exercise practises all three.

### Tasks

1. **Task 2.1 — A shared class attribute**

   - Add a class attribute `tax_rate = 0.23` to `Product` (inside the class, outside any method).
   - Add a method `price_with_tax()` that returns the price including tax, rounded to 2 decimal places.
   - Change `Product.tax_rate` to `0.10` and call `price_with_tax()` on two products. Then set `latte.tax_rate = 0` on **one** instance and compare both products again. Explain the result in a comment.
2. **Task 2.2 — Counting instances (and a pitfall)**

   - Add a class attribute `total_products = 0` and increase it by 1 inside `__init__`.
   - First write the increment as `self.total_products += 1`. Create three products and print `Product.total_products`.
   - Then change it to `Product.total_products += 1` and repeat. Explain the difference in a comment.
3. **Task 2.3 — An alternative constructor with `@classmethod`**

   - Add `@classmethod` method `from_csv_row(cls, row)` that receives a string such as `"Latte,3.5,20"` and returns a new `Product`.
   - Convert `price` to `float` and `stock` to `int`.
   - Open `products.csv` with `with open(...)`, skip the header, and build a list called `menu` using `from_csv_row` for each line.
4. **Task 2.4 — A helper with `@staticmethod`**

   - Add `@staticmethod` method `is_valid_price(price)` that returns `True` only if `price` is greater than zero.
   - Call it on the class (`Product.is_valid_price(-1)`) and on an instance.
   - In a comment, explain why it needs neither `self` nor `cls`.

### Hints

- When Python looks up `latte.tax_rate`, it checks the instance first, then the class.
- `x += 1` on `self.something` **creates an instance attribute** if one does not already exist.
- Inside a classmethod, `cls(...)` creates an instance of the class, exactly like `Product(...)`.
- Remember `.strip()` before `.split(",")` (the `\n` at the end of each line).

### Code Template

```python
# EXERCISE 2 WORKSPACE

# Task 2.1
# TODO: Add tax_rate class attribute and price_with_tax()

# Task 2.2
# TODO: Count instances; compare self.total_products vs Product.total_products

# Task 2.3
# TODO: @classmethod from_csv_row(cls, row), then build menu from products.csv

# Task 2.4
# TODO: @staticmethod is_valid_price(price)
```

### Self-Check

- With `tax_rate = 0.23`: `Product("Espresso", 1.20, 50).price_with_tax()` → `1.48`
- `self.total_products += 1` version: `Product.total_products` stays `0`.
- `Product.total_products += 1` version: `Product.total_products` is `3` after three products.
- `menu` has 5 products, and `menu[1].name` is `"Latte"`.
- `Product.is_valid_price(-1)` → `False`

---

## Exercise 3: Dunder Methods — Making Objects Behave Like Built-ins

### Context

Dunder ("double underscore") methods let your objects work with Python's built-in tools: `print()`, `==`, `len()`, and `for` loops. You never call them directly; Python calls them for you.

### Tasks

1. **Task 3.1 — `__repr__` and `__str__`**

   - Print a `Product` **before** adding anything. Note the unhelpful output.
   - Add `__repr__` returning text like `Product('Latte', 3.5, 20)` (what a developer would type to recreate it).
   - Add `__str__` returning text like `Latte — €3.50 (20 in stock)` (friendly for users).
   - Compare `print(latte)`, `repr(latte)`, and `print([latte, croissant])`. Which method does each use?
2. **Task 3.2 — `__eq__`**

   - Create two separate products with the same name and price. Compare them with `==` and `is`.
   - Add `__eq__` so that two products are equal when their name **and** price match.
   - Compare again with `==` and `is`. Explain the difference in a comment.
3. **Task 3.3 — A container class: `__len__` and `__iter__`**

   - Create a class `Cart` whose `__init__` starts with an empty list `items`.
   - Add a method `add(product)`.
   - Add `__len__` so `len(cart)` returns the number of items.
   - Add `__iter__` so `for product in cart:` works.
4. **Task 3.4 — Totals**

   - Add a method `total()` that returns the sum of all item prices, using a **generator expression** inside `sum()`.
   - Add 2 lattes and 1 espresso. Print `len(cart)`, loop over the cart printing each item, and print the total.

### Hints

- Without `__repr__`/`__str__`, Python shows the class name and a memory address.
- Lists display their items using `__repr__`, not `__str__`.
- `__eq__(self, other)` must **return** a Boolean.
- `__iter__` must return an iterator. Which built-in function turns a list into an iterator? (See `notes.md` Chapter 13.)

### Code Template

```python
# EXERCISE 3 WORKSPACE

# Task 3.1
# TODO: Add __repr__ and __str__ to Product; compare print, repr and list display

# Task 3.2
# TODO: Add __eq__; compare == and is

# Task 3.3
# TODO: Define Cart with add(), __len__ and __iter__

# Task 3.4
# TODO: Add total() using a generator expression
```

### Self-Check

- `print(latte)` → `Latte — €3.50 (20 in stock)`
- `print([latte])` → `[Product('Latte', 3.5, 20)]`
- Two separate products with equal name and price: `==` → `True`, `is` → `False`
- Cart with 2 lattes and 1 espresso: `len(cart)` → `3`, `cart.total()` → `8.2`

---

## Exercise 4: Inheritance and `super()`

### Context

Inheritance lets a new class reuse and extend an existing one. A child class gets every method of its parent, can add new ones, and can **override** existing ones. `super()` lets the child call the parent's version. This exercise uses a small game.

### Tasks

1. **Task 4.1 — The parent class**

   - Define `Character` with `name` and `health`.
   - Add `take_damage(amount)`, which lowers health but never below 0.
   - Add `is_alive()` and a `__str__` returning something like `Conan (85 HP)`.
2. **Task 4.2 — Override a method with `super()`**

   - Define `Warrior(Character)` with an extra `armor` attribute. Its `__init__` must call `super().__init__(...)` for `name` and `health`.
   - Override `take_damage(amount)`: reduce the damage by `armor` (never below 0), then call the parent's `take_damage` with the reduced amount.
3. **Task 4.3 — Add a new method**

   - Define `Mage(Character)` with an extra `mana` attribute.
   - Add `cast_spell(target)`: costs 10 mana and deals 25 damage to `target`. If there is not enough mana, print `<name> is out of mana`.
   - Have the mage cast at a warrior until the mage runs out of mana.
4. **Task 4.4 — Polymorphism and type checks**

   - Build a list with one `Character("Villager", 50)`, one `Warrior("Conan", 100, 5)` and one `Mage("Merlin", 80, 30)`.
   - Loop over the list, call `take_damage(20)` on each and print each one.
   - Print the results of `isinstance(conan, Character)`, `isinstance(conan, Mage)` and `issubclass(Mage, Character)`.

### Hints

- `class Warrior(Character):` — the parentheses name the parent class.
- Writing the parent's health logic again inside `Warrior` is duplication. Let `super()` do it.
- The loop in Task 4.4 calls the *same method name* on every object, but each class runs its own version.

### Code Template

```python
# EXERCISE 4 WORKSPACE

# Task 4.1
# TODO: Define Character with take_damage, is_alive and __str__

# Task 4.2
# TODO: Define Warrior(Character); use super() in __init__ and take_damage

# Task 4.3
# TODO: Define Mage(Character) with cast_spell(target)

# Task 4.4
# TODO: Loop over mixed characters; check isinstance / issubclass
```

### Self-Check

- `Warrior("Conan", 100, 5)` hit by `cast_spell` → `Conan (80 HP)` (25 damage − 5 armor)
- `Mage("Merlin", 80, 30)` can cast 3 spells; the 4th prints `Merlin is out of mana`.
- Task 4.4 after `take_damage(20)`: `Villager (30 HP)`, `Conan (85 HP)`, `Merlin (60 HP)`
- `isinstance(conan, Character)` → `True`; `isinstance(conan, Mage)` → `False`; `issubclass(Mage, Character)` → `True`

---

## Exercise 5: Encapsulation — `@property` Getters and Setters

### Context

A property looks like a plain attribute from outside, but runs your code when it is read or assigned. This lets you **validate** data (no negative prices) without changing how other code uses the object.

### Tasks

1. **Task 5.1 — A validated attribute**

   - In a new version of `Product`, store the price in `self._price`.
   - Add a `price` property (getter) that returns `self._price`.
   - Add a `price` setter that raises `ValueError("Price must be positive")` when the new value is not above zero.
2. **Task 5.2 — Validation on creation**

   - Make `__init__` assign `self.price = price` (not `self._price`), so the setter also runs during creation.
   - Confirm that `Product("Latte", -3, 10)` raises `ValueError`.
3. **Task 5.3 — Handle the error gracefully**

   - Wrap an invalid assignment (`latte.price = -1`) in `try / except ValueError` and print the error message.
   - Print `latte.price` afterwards to show the old value is unchanged.
4. **Task 5.4 — A read-only property**

   - Add a `price_with_tax` property **with no setter**.
   - Try `latte.price_with_tax = 5`. Read the error and explain it in a comment.
   - In a comment, explain what the leading underscore in `_price` communicates to other programmers.

### Hints

- The setter is declared with `@price.setter` above a second method also named `price`.
- If the getter returned `self.price` instead of `self._price`, the property would call itself forever. Why?
- Python does not truly hide `_price`; the underscore is a convention.

### Code Template

```python
# EXERCISE 5 WORKSPACE

# Task 5.1
# TODO: price property with getter and validating setter

# Task 5.2
# TODO: Assign through the setter in __init__; test invalid creation

# Task 5.3
# TODO: try / except ValueError around an invalid assignment

# Task 5.4
# TODO: Read-only price_with_tax property; try assigning to it
```

### Self-Check

- `latte.price = -1` → `ValueError: Price must be positive`, and `latte.price` keeps its old value.
- `latte.price_with_tax = 5` → `AttributeError` (the exact wording depends on your Python version).

---

## Exercise 6: Dataclasses

### Context

Many classes mostly store data. `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you, which is the boilerplate you wrote by hand in Exercises 1 and 3.

### Tasks

1. **Task 6.1 — Rewrite `Product` as a dataclass**

   - Define `@dataclass class Product` with fields `name: str`, `price: float` and `stock: int = 0`.
   - Create two products, print one, and compare two equal products with `==`.
   - In a comment, list which methods you no longer had to write.
2. **Task 6.2 — The mutable default trap**

   - Define `@dataclass class Cart` with a field `items: list = []`. Run it and read the error.
   - Fix it using `field(default_factory=list)`.
   - Create two carts, add an item to one, and confirm the other is still empty.
3. **Task 6.3 — Validation with `__post_init__`**

   - Add a `__post_init__` method to the `Product` dataclass that raises `ValueError` if `price` is not above zero.
   - Confirm that `Product("Latte", -1)` raises the error.
4. **Task 6.4 — Immutable records with `frozen=True`**

   - Define `@dataclass(frozen=True) class Position` with `x: int` and `y: int`.
   - Try to change `x` after creation. Read the error.
   - In a comment, explain when an unchangeable object is useful (think of a game board coordinate).

### Hints

- `from dataclasses import dataclass, field`
- Fields with defaults must come after fields without defaults (the same rule as function parameters, `notes.md` Chapter 4).
- `__post_init__` runs automatically, right after the generated `__init__` finishes.

### Code Template

```python
# EXERCISE 6 WORKSPACE
from dataclasses import dataclass, field

# Task 6.1
# TODO: Product dataclass; print and compare

# Task 6.2
# TODO: Cart with items: list = [] -> read error -> fix with default_factory

# Task 6.3
# TODO: __post_init__ price validation

# Task 6.4
# TODO: Frozen Position dataclass; try to modify it
```

### Self-Check

- `print(Product("Latte", 3.5, 20))` → `Product(name='Latte', price=3.5, stock=20)`
- `items: list = []` → `ValueError` mentioning `mutable default`
- Changing `x` on a frozen `Position` → `FrozenInstanceError`

---

# Part B — Context Managers

## Exercise 7: The `with` Statement and Class-Based Context Managers

### Context

A context manager guarantees that **setup** happens when a `with` block starts and **cleanup** happens when it ends, even if an error occurs inside the block. Any class with `__enter__` and `__exit__` dunder methods is a context manager.

### Tasks

1. **Task 7.1 — See the cleanup happen**

   - Open `products.csv` with `with open(...) as file:`.
   - Print `file.closed` inside the block and again after the block.
2. **Task 7.2 — A `Timer` context manager**

   - Define a class `Timer`.
   - `__enter__` records the start time with `time.perf_counter()` and returns `self`.
   - `__exit__(self, exc_type, exc_value, traceback)` prints how many seconds the block took.
   - Time `sum(range(1_000_000))` inside `with Timer():`.
3. **Task 7.3 — Cleanup despite an error**

   - Define a class `ShopOpen` that prints `Shop opened` in `__enter__` and `Shop closed` in `__exit__`.
   - Inside the `with` block, deliberately raise `ValueError("Out of milk")`.
   - In `__exit__`, print `exc_type`. Wrap the whole `with` statement in `try / except ValueError` so the program continues.
   - Confirm that `Shop closed` printed **before** your `except` block ran.
4. **Task 7.4 — What `as` receives**

   - Make `ShopOpen.__enter__` return a new empty `Cart` (from Exercise 3 or 6).
   - Use `with ShopOpen() as cart:` and add a product inside the block.
   - Predict, then test: what does `as` receive if `__enter__` returns nothing?

### Hints

- The `as` variable receives **whatever `__enter__` returns**, not the context manager itself (unless `__enter__` returns `self`).
- When no error occurs, all three `__exit__` arguments are `None`.
- If `__exit__` returns `True`, the error is silenced. Returning `None` or `False` lets it continue upward.

### Code Template

```python
# EXERCISE 7 WORKSPACE
import time

# Task 7.1
# TODO: Print file.closed inside and after the with block

# Task 7.2
# TODO: Timer class with __enter__ and __exit__

# Task 7.3
# TODO: ShopOpen class; raise inside the block; inspect exc_type

# Task 7.4
# TODO: Return a Cart from __enter__ and use it with "as"
```

### Self-Check

- Task 7.1 prints `False`, then `True`.
- Task 7.3 order: `Shop opened` first, then both `__exit__` prints (`<class 'ValueError'>` and `Shop closed`), and only then your `except` message.
- Task 7.4 without a return value: `as` receives `None`.

---

## Exercise 8: Generator-Based Context Managers with `@contextmanager`

### Context

Writing a whole class for setup/cleanup can be heavy. The `@contextmanager` decorator from `contextlib` turns a **generator function** into a context manager: code before `yield` is the setup, code after `yield` is the cleanup.

### Tasks

1. **Task 8.1 — Rewrite `ShopOpen` as a function**

   - Write `shop_open()` decorated with `@contextmanager`: print `Shop opened`, `yield`, then print `Shop closed`.
   - Use it normally, then raise an error inside the block. Does `Shop closed` still print?
   - Fix it with `try / finally` so cleanup always runs.
2. **Task 8.2 — Yield a value**

   - Write `open_log(filename)` that opens a file for writing, yields the file object, and closes it in `finally`.
   - Use `with open_log("shop_log.txt") as log:` to write three lines.
   - Read the file back with a normal `with open(...)` and print its lines.
3. **Task 8.3 — Several context managers at once**

   - Write a generator-based `timer()` context manager.
   - Use `timer()` and `open_log(...)` together in **one** `with` statement, separated by a comma.
4. **Task 8.4 — Compare the two styles**

   - In a comment or Markdown table, compare class-based and `@contextmanager` context managers: where the setup goes, where the cleanup goes, what `as` receives, and how errors are handled.

### Hints

- `from contextlib import contextmanager`
- The value after `yield` is what `as` receives.
- An exception inside the `with` block is raised **at the `yield` line** inside your generator. What does that mean for code written after `yield`?

### Code Template

```python
# EXERCISE 8 WORKSPACE
from contextlib import contextmanager
import time

# Task 8.1
# TODO: shop_open() with @contextmanager; then add try / finally

# Task 8.2
# TODO: open_log(filename) yielding a file object

# Task 8.3
# TODO: timer() context manager; combine with open_log in one with statement

# Task 8.4
# TODO: Compare class-based vs @contextmanager
```

### Self-Check

- Task 8.1 without `try / finally`: an error inside the block means `Shop closed` is **not** printed.
- Task 8.2: `shop_log.txt` contains your three lines.

---

# Part C — Decorators

## Exercise 9: Functions as Objects and Closures

### Context

Before writing decorators, you need three facts: functions are objects you can pass around, functions can be defined inside other functions, and an inner function can **remember** variables from the function that created it (a closure).

### Tasks

1. **Task 9.1 — Functions are objects**

   - Define `add(a, b)` and `subtract(a, b)`.
   - Store them in a dictionary `operations = {"add": ..., "subtract": ...}` and call one by its key.
   - Write `apply_twice(func, value)` that calls `func` on `value`, then calls `func` again on the result. Test it with a function `double(x)`.
2. **Task 9.2 — Nested functions**

   - Write `make_greeting(name)` with an inner function `build()` that returns `"Hello, " + name`. The outer function returns `build()`'s result.
   - Try calling `build()` from outside. Read the error and explain it in a comment.
3. **Task 9.3 — Returning a function (closure)**

   - Write `make_multiplier(n)` that **returns** an inner function (without calling it) that multiplies its argument by `n`.
   - Create `double = make_multiplier(2)` and `triple = make_multiplier(3)`, then call both on `5`.
   - Print `double.__closure__[0].cell_contents`. What is stored there?
4. **Task 9.4 — `nonlocal`**

   - Write `make_counter()` returning a function that increases a `count` variable by 1 each time it is called and returns it.
   - First write it **without** `nonlocal` and read the error. Then fix it.

### Hints

- `func` (no parentheses) is the function object; `func()` calls it.
- Returning `inner` gives back the function; returning `inner()` gives back its result.
- Reading an outer variable works without `nonlocal`; **assigning** to it does not.

### Code Template

```python
# EXERCISE 9 WORKSPACE

# Task 9.1
# TODO: operations dictionary and apply_twice(func, value)

# Task 9.2
# TODO: make_greeting(name) with inner build(); try calling build() outside

# Task 9.3
# TODO: make_multiplier(n) returning a function; inspect __closure__

# Task 9.4
# TODO: make_counter() without, then with, nonlocal
```

### Self-Check

- `apply_twice(double, 3)` → `12`
- Calling `build()` outside → `NameError`
- `double(5)` → `10`; `triple(5)` → `15`; `double.__closure__[0].cell_contents` → `2`
- Without `nonlocal` → `UnboundLocalError`; with it, three calls return `1`, `2`, `3`

---

## Exercise 10: Writing Your First Decorators

### Context

A decorator is a function that **receives a function and returns a new function** that adds behaviour around the original. The `@` symbol is a shortcut for reassigning the function to the decorated version.

### Tasks

1. **Task 10.1 — Decorate by hand, then with `@`**

   - Write a decorator `announce(func)` whose inner `wrapper()` prints `Calling <function name>`, calls `func()`, then prints `Finished`.
   - Define `open_shop()` that prints `Doors open`. Decorate it by hand: `open_shop = announce(open_shop)`.
   - Define a second function and decorate it with `@announce` instead. In a comment, explain why the two approaches are equivalent.
2. **Task 10.2 — Accept any arguments and return the result**

   - Apply `@announce` to `add(a, b)`, which returns `a + b`. Call `add(2, 3)` and read the error.
   - Fix `wrapper` so it accepts any positional and keyword arguments and passes them to `func`.
   - Print `add(2, 3)`. If it prints `None`, fix `wrapper` so it returns the original function's result.
3. **Task 10.3 — Keep the original name and docstring**

   - Give `add` a docstring. Print `add.__name__` and `add.__doc__` after decorating.
   - Fix the decorator with `functools.wraps` and print them again.
4. **Task 10.4 — Two practical decorators**

   - Write `timer(func)`, which prints how long the decorated function took.
   - Write `count_calls(func)`, which stores the number of calls in an attribute on the wrapper (`wrapper.calls`).
   - Decorate a function with `@count_calls`, call it three times, and print `.calls`.

### Hints

- The decorator's inner function is a closure: it remembers `func`.
- `*args` collects positional arguments into a tuple and `**kwargs` collects keyword arguments into a dictionary (`notes.md` Chapter 4).
- Functions are objects, so you can attach attributes to them like any other object.

### Code Template

```python
# EXERCISE 10 WORKSPACE
import functools
import time

# Task 10.1
# TODO: announce(func); decorate by hand, then with @

# Task 10.2
# TODO: Make wrapper accept *args / **kwargs and return the result

# Task 10.3
# TODO: Inspect __name__ / __doc__; fix with functools.wraps

# Task 10.4
# TODO: timer(func) and count_calls(func)
```

### Self-Check

- Before the fix in 10.2: `TypeError` (wrapper takes 0 positional arguments)
- After the fix: `add(2, 3)` prints `Calling add`, `Finished`, then `5`
- Without `wraps`: `add.__name__` → `'wrapper'`. With `wraps`: `'add'`
- After three calls: `.calls` → `3`

---

## Exercise 11: Decorators with Arguments and Stacking

### Context

Sometimes a decorator needs settings, such as how many times to repeat. That requires **one more layer**: a function that takes the settings and returns the actual decorator. Several decorators can also be stacked on one function.

### Tasks

1. **Task 11.1 — A decorator factory**

   - Write `repeat(n)` so that `@repeat(3)` above a function makes it run 3 times per call.
   - In a comment, name the three layers and say what each one receives.
2. **Task 11.2 — Stacking order**

   - Decorate one function with both `@announce` and `@timer` (from Exercise 10). Predict the printed order, then run it.
   - Swap the two decorators and run again.
   - Remove `functools.wraps` from `timer` only. Which function name does `announce` now print, and why?
3. **Task 11.3 — Decorating a method**

   - Apply `@timer` to the `total()` method of your `Cart` class.
   - In a comment, explain how `self` reaches the original method through the wrapper.
4. **Task 11.4 — You have been using decorators all along**

   - Complete this table in a comment or Markdown file:

     | Decorator | Receives | Gives back |
     | :--- | :--- | :--- |
     | `@property` | | |
     | `@classmethod` | | |
     | `@staticmethod` | | |
     | `@dataclass` | | |
     | `@contextmanager` | | |

### Hints

- `@repeat(3)` is evaluated first. Its *result* is what decorates the function.
- Stacked decorators are applied **bottom-up** (closest to the function first), but the outermost wrapper runs first when called.
- `self` is just the first positional argument, so `*args` carries it.

### Code Template

```python
# EXERCISE 11 WORKSPACE
import functools
import time

# Task 11.1
# TODO: repeat(n) decorator factory

# Task 11.2
# TODO: Stack @announce and @timer; swap; remove wraps from timer

# Task 11.3
# TODO: Decorate Cart.total with @timer

# Task 11.4
# TODO: Fill in the decorator table
```

### Self-Check

- `@repeat(3)` on a function printing `"Hi"` → `Hi` printed 3 times per call
- `@announce` above `@timer`: `Calling …` prints first and `Finished` prints last, with the timing line between.
- Without `wraps` in `timer` (and `timer` below `announce`): `announce` prints `Calling wrapper`

---

# Part D — Capstone

## Exercise 12: A Coffee Shop Day

### Context

Combine everything: dataclasses, a class method, dunder methods, a decorator and a context manager in one small program.

### Tasks

1. **Task 12.1 — The model**

   - Use a `Product` dataclass with validation (Exercise 6).
   - Create a class `CoffeeShop` with a `menu` dictionary (product name → `Product`) and a list `orders`.
   - Add a `@classmethod` `from_csv(cls, filename)` that builds a shop from `products.csv`.
   - Add `__len__` returning the number of orders placed.
2. **Task 12.2 — A logging decorator**

   - Write a decorator `log_order` that prints `Order: <arguments>` before the method runs and `Order failed: <error>` if the method raises an exception (and then re-raises it).
   - Add a method `place_order(name, quantity)` decorated with `@log_order`. It should raise `ValueError` for an unknown product or insufficient stock; otherwise reduce stock and record the order.
3. **Task 12.3 — A business-day context manager**

   - Write a context manager `business_day(shop)` (class-based or `@contextmanager`, your choice).
   - On enter, print `Open for business`. On exit, **always** print `Closed — <n> orders today`, even if an error escaped.
4. **Task 12.4 — Run a day**

   - Inside `with business_day(shop):`, place two valid orders, then one order for a `Croissant` (out of stock), each in its own `try / except`.
   - Finally, place an order for `"Tea"` **without** a `try / except` and wrap the whole `with` in an outer `try / except` instead. Confirm the closing summary still prints.

### Hints

- Reuse your Exercise 10 decorator pattern; this one needs `try / except` inside the wrapper.
- `raise` on its own inside an `except` block re-raises the current error.
- `len(shop)` works inside your context manager once `__len__` exists.

### Code Template

```python
# EXERCISE 12 WORKSPACE

# Task 12.1
# TODO: Product dataclass, CoffeeShop with from_csv and __len__

# Task 12.2
# TODO: log_order decorator and place_order method

# Task 12.3
# TODO: business_day context manager

# Task 12.4
# TODO: Run the day, including failing orders
```

### Self-Check

- The Croissant order prints `Order failed: …` and does not count as an order.
- The closing line reads `Closed — 2 orders today`, and it prints even after the `"Tea"` error.

---

## Final Review: Explain the Concepts in Your Own Words

Answer in a comment or in `notes.md`:

1. What is the difference between a class attribute and an instance attribute? When would you use each?
2. What do `self` and `cls` refer to? Which kinds of methods receive which?
3. Why does `print([product])` use `__repr__` rather than `__str__`?
4. What does `super()` give you, and why is it better than calling the parent class by name?
5. Why should `__init__` assign through a property setter rather than directly to `_price`?
6. Why is `field(default_factory=list)` needed in a dataclass?
7. What exactly does `as` receive in a `with` statement?
8. Why does cleanup code after `yield` need `try / finally`?
9. What is a closure, and why do decorators depend on closures?
10. What problem does `functools.wraps` solve?
11. Why does a decorator with arguments need three layers of functions?
12. In what order do stacked decorators wrap the function, and in what order do they run?

---

## Quick Reference: Syntax Shapes

| Concept | Syntax shape |
| :--- | :--- |
| Define a class | `class Name:` |
| Initialiser | `def __init__(self, ...):` |
| Class attribute | assigned in the class body, outside methods |
| Class method | `@classmethod` above `def method(cls, ...):` |
| Static method | `@staticmethod` above `def method(...):` |
| Readable text | `def __str__(self):` |
| Developer text | `def __repr__(self):` |
| Equality | `def __eq__(self, other):` |
| `len()` support | `def __len__(self):` |
| `for` loop support | `def __iter__(self):` |
| Inheritance | `class Child(Parent):` |
| Call parent method | `super().method(...)` |
| Property getter | `@property` |
| Property setter | `@name.setter` |
| Dataclass | `@dataclass` above `class Name:` |
| Mutable default in a dataclass | `field(default_factory=list)` |
| Class-based context manager | `__enter__(self)` and `__exit__(self, exc_type, exc_value, traceback)` |
| Generator-based context manager | `@contextmanager` above a function with one `yield` |
| Change an enclosing variable | `nonlocal name` |
| Apply a decorator | `@decorator` above `def` |
| Preserve metadata | `@functools.wraps(func)` above the wrapper |
| Decorator with arguments | `@decorator(arg)` |

**End of workbook.**
