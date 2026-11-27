# Python Data Science Toolbox: Revision Workbook — Generators, Pandas & Visualisation

This workbook revises the concepts covered in the recent Python Data Science Toolbox lessons. It follows the practical, task-based format of the main practice workbook.

**Topics covered:** generator functions and `yield`, iterators and `next()`, file handling, CSV reading, Pandas DataFrames and Series, `read_csv()` with `chunksize`, Boolean filtering, `zip()` and tuple unpacking, list comprehensions, `pd.concat()`, reusable functions, and Matplotlib.

**How to use this workbook**

- Work through the exercises in order. Each one builds on earlier concepts.
- Try the tasks before looking at the hints.
- The code templates are intentionally incomplete.
- The verification reference is at the end. Avoid checking it until you have attempted the exercises.

---

## Setup & Sample Data Generation

Run this setup code once in your local Python environment. It creates two CSV files used throughout the workbook.

```python
import pandas as pd
import matplotlib.pyplot as plt

# Small dataset for basic CSV and DataFrame exercises
sales_data = {
    "OrderID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Country": ["Portugal", "Spain", "Portugal", "France", "Spain", "Portugal", "France", "Spain"],
    "Year": [2021, 2021, 2022, 2021, 2022, 2023, 2022, 2023],
    "Total Population": [1000, 2000, 1100, 1500, 2100, 1200, 1600, 2200],
    "Urban population (% of total)": [60, 80, 65, 75, 82, 68, 78, 84],
    "Units": [2, 3, 1, 4, 2, 5, 3, 2],
    "UnitPrice": [100.0, 50.0, 120.0, 80.0, 60.0, 90.0, 75.0, 55.0]
}

df_setup = pd.DataFrame(sales_data)
df_setup.to_csv("population_sales.csv", index=False)

# Larger dataset for chunk-reading exercises
large_data = {
    "OrderID": range(1001, 1121),
    "Country": ["Portugal", "Spain", "France", "Germany"] * 30,
    "Year": [2021, 2022, 2023] * 40,
    "Units": [2, 4, 1, 3, 5, 2] * 20,
    "UnitPrice": [100.0, 50.0, 80.0, 120.0, 60.0, 90.0] * 20,
    "Discount": [0.0, 0.10, 0.05, 0.15, 0.0, 0.20] * 20
}

pd.DataFrame(large_data).to_csv("large_sales.csv", index=False)

print("Setup complete: population_sales.csv and large_sales.csv created.")
```

Expected output:

```text
Setup complete: population_sales.csv and large_sales.csv created.
```

---

## Exercise 1: Iterables, Iterators, `next()` and Generator Functions

### Context

A generator produces values when they are requested instead of creating all values immediately. In this exercise, you will compare a list with a generator and write your own generator function.

### Tasks

1. **Task 1.1 — Create an iterator from a list**

   - Given:
     ```python
     cities = ["Lisbon", "Madrid", "Paris", "Berlin"]
     ```
   - Use `iter()` to create an iterator called `city_iterator`.
   - Use `next()` twice and print each returned city.
   - Continue consuming the iterator with a `for` loop.
2. **Task 1.2 — Create a generator expression**

   - Create a generator expression called `squared_numbers` that generates the squares of numbers from 1 to 5.
   - Print its type using `type()`.
   - Use `next()` twice, then use a `for` loop to retrieve the remaining values.
   - Explain why the first two values do not appear again in the loop.
3. **Task 1.3 — Write a generator function**

   - Define a function called `generate_order_ids(limit)`.
   - Use a loop to generate IDs from 1 up to `limit`.
   - Use `yield` to provide each ID.
   - Create a generator with a limit of 4 and retrieve its values using a `for` loop.
4. **Task 1.4 — Understand when execution pauses**

   - Create a generator function that prints `"Preparing"`, yields `"Order ready"`, then prints `"Resuming"` and yields `"Order dispatched"`.
   - Create the generator object.
   - Observe what is printed when you create it, when you call `next()` once, and when you call `next()` a second time.

### Hints

- Calling a generator function creates a generator object; it does not immediately run the function body.
- `yield` pauses execution and remembers the function's state.
- An exhausted iterator does not restart automatically.

### Code Template

```python
# EXERCISE 1 WORKSPACE

# Task 1.1
cities = ["Lisbon", "Madrid", "Paris", "Berlin"]
# TODO: Create iterator, call next() twice, then consume the rest

# Task 1.2
# TODO: Create a generator expression for squares from 1 to 5

# Task 1.3
# TODO: Define generate_order_ids(limit) using yield

# Task 1.4
# TODO: Define a generator function with the two print statements and two yields
```

---

## Exercise 2: File Handling and Reading CSV Data

### Context

Python can read files through file objects. The `with open(...)` structure manages the file safely, while methods such as `readline()`, `read()` and iteration allow you to retrieve its contents in different ways.

### Tasks

1. **Task 2.1 — Open a file safely**

   - Open `population_sales.csv` using `with open(...)` and bind the file objethct to `file`.
   - Read the first line using `.readline()`.
   - Print the line after removing surrounding whitespace with `.strip()`.
2. **Task 2.2 — Read the remaining lines**

   - Open the file again.
   - Consume the header with `.readline()`.
   - Iterate over the remaining file object using a `for` loop.
   - Print each line after applying `.strip()`.
3. **Task 2.3 — Compare read methods**

   - Open the file and use `.read()` to retrieve its contents as one string.
   - Open it again and use `.readlines()` to retrieve the lines as a list.
   - Print the type of each result.
   - In a comment, explain the difference between the returned objects.
4. **Task 2.4 — Split a CSV line**

   - Given:
     ```python
     line = "Portugal,2021,1000,60"
     ```
   - Use `.split(",")` to turn it into a list.
   - Access the country using index `0` and the year using index `1`.

### Hints

- `.readline()` reads one line from the current file position.
- A file object's position advances as you read.
- `.read()` returns a string; `.readlines()` returns a list of strings.
- A file object can be iterated over directly.

### Code Template

```python
# EXERCISE 2 WORKSPACE

# Task 2.1
# TODO: Open population_sales.csv and read the header

# Task 2.2
# TODO: Skip the header and loop over the remaining lines

# Task 2.3
# TODO: Compare read() and readlines()

# Task 2.4
line = "Portugal,2021,1000,60"
# TODO: Split the line and access the first two values
```

---

## Exercise 3: Pandas — DataFrames, Series and CSV Import

### Context

Pandas is a library for working with structured data. A DataFrame is a labelled two-dimensional table, while a Series is a single labelled column. You will practise importing data and selecting columns and rows.

### Tasks

1. **Task 3.1 — Read a CSV into a DataFrame**

   - Use `pd.read_csv("population_sales.csv")` and assign the result to `df`.
   - Print `type(df)`, `df.shape`, and `df.head()`.
   - Identify which result is an attribute and which calls are methods/functions.
2. **Task 3.2 — Select a Series and a DataFrame**

   - Select the `Country` column using single square brackets and assign it to `country_series`.
   - Select the same column using double square brackets and assign it to `country_frame`.
   - Print the type of both objects.
   - Explain why they are different.
3. **Task 3.3 — Select rows and columns**

   - Use Boolean indexing to select rows where `Country` is `"Portugal"`.
   - From those rows, display only `Year` and `Total Population`.
   - Use `.loc[]` to select the row with index label `0` and the `Country` column.
   - Use `.iloc[]` to select the first row and second column by position.
4. **Task 3.4 — Convert between Pandas and Python structures**

   - Convert the `Country` Series into a Python list using `.tolist()`.
   - Convert the DataFrame into a list of dictionaries using `.to_dict(orient="records")`.
   - Print the first dictionary in that list.

### Hints

- `df["Country"]` returns a Series.
- `df[["Country"]]` returns a DataFrame.
- `df.shape` is an attribute, so it has no parentheses.
- `.loc[]` uses labels; `.iloc[]` uses integer positions.

### Code Template

```python
# EXERCISE 3 WORKSPACE
import pandas as pd

df = pd.read_csv("population_sales.csv")

# Task 3.1
# TODO: Inspect type, shape and first rows

# Task 3.2
# TODO: Select Country as a Series and as a DataFrame

# Task 3.3
# TODO: Filter Portugal and practise loc / iloc

# Task 3.4
# TODO: Convert a Series to a list and a DataFrame to records
```

---

## Exercise 4: Boolean Indexing and Filtering DataFrames

### Context

A comparison such as `df["Country"] == "Portugal"` creates a Boolean Series. To actually select matching rows, place that condition inside square brackets on the DataFrame.

### Tasks

1. **Task 4.1 — Inspect a Boolean condition**

   - Load `population_sales.csv`.
   - Compare the `Country` column with `"Portugal"`.
   - Assign the result to `is_portugal`.
   - Print it and inspect its type.
2. **Task 4.2 — Filter rows**

   - Use `is_portugal` inside square brackets on the original DataFrame.
   - Assign the result to `portugal_rows`.
   - Print the result and confirm that it is a DataFrame.
3. **Task 4.3 — Filter with two conditions**

   - Select rows where `Country` is `"Portugal"` and `Year` is greater than or equal to `2022`.
   - Use `&` between the two conditions.
   - Put parentheses around each individual comparison.
4. **Task 4.4 — Diagnose a common error**

   - Create a Boolean Series by comparing `df["Country"]` with `"Spain"`.
   - Assign that Boolean Series to a variable.
   - Try to select `Total Population` from that variable and observe the error.
   - Explain why the Boolean Series does not contain the original DataFrame's columns.
   - Correct the operation by filtering the original DataFrame.

### Hints

- A Boolean Series contains `True` and `False` values.
- `df[condition]` returns the matching rows.
- Use `&` for AND and `|` for OR in Pandas conditions. Do not use Python's `and` or `or` between Series conditions.

### Code Template

```python
# EXERCISE 4 WORKSPACE
df = pd.read_csv("population_sales.csv")

# Task 4.1
# TODO: Create and inspect a Boolean Series

# Task 4.2
# TODO: Use the Boolean Series to filter the DataFrame

# Task 4.3
# TODO: Filter Portugal rows from 2022 onwards

# Task 4.4
# TODO: Reproduce and explain the Boolean-Series vs DataFrame distinction
```

---

## Exercise 5: `zip()`, Tuples, Indexing and Tuple Unpacking

### Context

The built-in `zip()` function combines corresponding values from multiple iterables. It produces tuples. You can access tuple values by index or unpack them directly into variables.

### Tasks

1. **Task 5.1 — Zip two DataFrame columns**

   - Load `population_sales.csv`.
   - Create a `zip()` object from the `Total Population` and `Urban population (% of total)` columns.
   - Assign it to `population_pairs`.
   - Print its type.
   - Convert it to a list called `population_list` and print the first three tuples.
2. **Task 5.2 — Access tuple values by index**

   - Take the first tuple in `population_list`.
   - Print its first value using index `0`.
   - Print its second value using index `1`.
3. **Task 5.3 — Unpack tuples in a loop**

   - Iterate over `population_list` using `for total_population, urban_percentage in population_list:`.
   - Print both values for each row.
4. **Task 5.4 — Calculate urban population using a list comprehension**

   - Create a list named `urban_population`.
   - For each tuple, multiply total population by the urban percentage and by `0.01`.
   - Convert each calculated result to an integer using `int()`.
   - Complete this task twice: first with `tup[0]` and `tup[1]`, then with tuple unpacking.
5. **Task 5.5 — Understand the syntax**

   - In comments, explain the difference between:
     ```python
     [tup[0] * tup[1] for tup in population_list]
     [total * percentage for total, percentage in population_list]
     ```
   - Confirm that both expressions calculate corresponding tuple values.

### Hints

- A `zip` object is an iterator; convert it to a list if you need to inspect or reuse all its values.
- `tup[0]` means the first element; `tup[1]` means the second.
- In tuple unpacking, Python assigns the tuple's elements to the variables in order.

### Code Template

```python
# EXERCISE 5 WORKSPACE
df = pd.read_csv("population_sales.csv")

# Task 5.1
# TODO: Zip the two columns, inspect the type, convert to list

# Task 5.2
# TODO: Access the two values in the first tuple

# Task 5.3
# TODO: Iterate using tuple unpacking

# Task 5.4
# TODO: Build urban_population using indexing, then unpacking
```

---

## Exercise 6: List Comprehensions and Creating DataFrame Columns

### Context

A list comprehension can transform each item in an iterable and create a new list. Pandas allows you to assign a list of calculated values to a new DataFrame column, provided the list length matches the number of rows.

### Tasks

1. **Task 6.1 — Build a calculated column**

   - Load `population_sales.csv`.
   - Create a list of tuples using `zip()` from `Total Population` and `Urban population (% of total)`.
   - Convert the zip object into a list.
   - Use a list comprehension with tuple indexing to calculate the urban population as an integer.
   - Assign the resulting list to a new column named `Total Urban Population`.
2. **Task 6.2 — Repeat with tuple unpacking**

   - Create the same column using tuple unpacking inside the list comprehension.
   - Use a separate DataFrame copy so you can compare the two approaches.
3. **Task 6.3 — Validate the result**

   - Display the columns `Country`, `Year`, `Total Population`, `Urban population (% of total)`, and `Total Urban Population`.
   - Check that the new column contains integer values.
   - Compare one row's calculated result manually.
4. **Task 6.4 — Compare a list comprehension with a loop**

   - Build a list called `order_values` using a normal `for` loop and `.append()`, calculating `Units * UnitPrice`.
   - Re-create the same list with a list comprehension.
   - Confirm the lists contain the same values.

### Hints

- The percentage must be converted into a decimal by multiplying by `0.01` or dividing by `100`.
- `int()` converts the calculated value to an integer.
- A DataFrame column assignment expects one value per row.

### Code Template

```python
# EXERCISE 6 WORKSPACE
df = pd.read_csv("population_sales.csv")

# Task 6.1
# TODO: Zip columns, convert to list, calculate with tup[0] and tup[1]

# Task 6.2
# TODO: Repeat using tuple unpacking

# Task 6.3
# TODO: Inspect the new column and verify a calculation

# Task 6.4
# TODO: Calculate order values with a loop and a comprehension
```

---

## Exercise 7: Pandas `read_csv()` with `chunksize`

### Context

Normally, `pd.read_csv()` reads a CSV file into one DataFrame. When you provide `chunksize`, Pandas returns a `TextFileReader` iterator that yields smaller DataFrames (chunks) as you request them.

### Tasks

1. **Task 7.1 — Compare the return types**

   - Read `large_sales.csv` normally and assign the result to `full_df`.
   - Read the same file with `chunksize=20` and assign the result to `sales_reader`.
   - Print the type of both objects.
   - Explain why one is a DataFrame and the other is a `TextFileReader`.
2. **Task 7.2 — Retrieve the first chunk**

   - Use `next(sales_reader)` to retrieve the first DataFrame chunk.
   - Assign it to `first_chunk`.
   - Print `first_chunk.shape` and `first_chunk.head()`.
   - Explain why calling `next()` changes what the reader will provide next.
3. **Task 7.3 — Iterate through all chunks**

   - Create a fresh reader with `chunksize=25`.
   - Loop over it using `for chunk in reader:`.
   - Print each chunk's shape.
   - Count how many chunks the file produces.
4. **Task 7.4 — Process each chunk**

   - Read `large_sales.csv` again with `chunksize=30`.
   - For each chunk, calculate a new `Revenue` column as `Units * UnitPrice * (1 - Discount)`.
   - Print the first few rows of each processed chunk.
   - Do not concatenate the chunks in this task.

### Hints

- Without `chunksize`, `read_csv()` returns a DataFrame.
- With `chunksize`, it returns a `TextFileReader`, which is an iterator (not a generator object).
- A chunk is a normal DataFrame.
- If you need to iterate from the start again, create a new reader by calling `pd.read_csv()` again.

### Code Template

```python
# EXERCISE 7 WORKSPACE

# Task 7.1
# TODO: Read normally and with chunksize; compare types

# Task 7.2
# TODO: Call next() on the reader and inspect the first chunk

# Task 7.3
# TODO: Use a fresh reader and count the chunks

# Task 7.4
# TODO: Process each chunk and add a Revenue column
```

---

## Exercise 8: Aggregating Data Across Chunks and `pd.concat()`

### Context

Chunking is useful when you want to process a large file incrementally. Sometimes you need a single final DataFrame; in other cases, you only need running totals or counts. This exercise covers both approaches.

### Tasks

1. **Task 8.1 — Count country occurrences across chunks**

   - Initialise an empty dictionary called `country_counts`.
   - Read `large_sales.csv` in chunks of 15 rows.
   - For each chunk, iterate over its `Country` column.
   - If the country already exists in the dictionary, increment its count.
   - Otherwise, create the key with a starting count of 1.
   - Print the final dictionary after all chunks have been processed.
2. **Task 8.2 — Use dictionary `.get()` for counting**

   - Repeat Task 8.1 using `country_counts.get(country, 0) + 1`.
   - Compare the two approaches.
3. **Task 8.3 — Concatenate filtered chunks**

   - Initialise an empty DataFrame called `portugal_data`.
   - Read `large_sales.csv` in chunks of 20 rows.
   - Filter each chunk to keep only rows where `Country` equals `"Portugal"`.
   - Add the filtered chunk to `portugal_data` using `pd.concat()`.
   - Print the shape of the final DataFrame and inspect its first rows.
4. **Task 8.4 — Why concatenate?**

   - In a comment, explain the difference between:
     - Processing a chunk and keeping only a running count.
     - Processing a chunk and concatenating its rows into a final DataFrame.
   - State one situation where each approach would be useful.

### Hints

- `pd.concat([existing_df, new_df])` combines DataFrames vertically by default.
- Start with an empty DataFrame, then concatenate each processed chunk.
- A filtered chunk can contain zero rows; concatenation still works.

### Code Template

```python
# EXERCISE 8 WORKSPACE
import pandas as pd

# Task 8.1
country_counts = {}
# TODO: Count country occurrences across chunks

# Task 8.2
# TODO: Repeat using dict.get()

# Task 8.3
portugal_data = pd.DataFrame()
# TODO: Filter each chunk and concatenate it to portugal_data

# Task 8.4
# TODO: Explain the difference between aggregation and concatenation
```

---

## Exercise 9: Matplotlib and Pandas Plotting

### Context

Matplotlib is a Python visualisation library. `matplotlib.pyplot` is a module commonly imported as `plt`. Pandas DataFrames also have a `.plot()` method that uses Matplotlib to create charts.

### Tasks

1. **Task 9.1 — Create a scatter plot through Pandas**

   - Load `population_sales.csv`.
   - Create a new column named `Total Urban Population` using the calculation from Exercise 6.
   - Create a scatter plot with `Year` on the x-axis and `Total Urban Population` on the y-axis.
   - Display it using `plt.show()`.
2. **Task 9.2 — Add chart labels**

   - Use `plt.xlabel()` to label the x-axis `Year`.
   - Use `plt.ylabel()` to label the y-axis `Urban population`.
   - Use `plt.title()` to add the title `Urban Population by Year`.
   - Display the plot.
3. **Task 9.3 — Compare chart types**

   - Create a line plot of `Year` against `Total Urban Population`.
   - Create a bar plot using `Country` and `Total Urban Population` (you may first group the data by country).
   - In comments, explain when a scatter plot, line plot and bar plot are useful.
4. **Task 9.4 — Understand the roles**

   - Identify which part of the following code calls a Pandas method and which part calls Matplotlib:
     ```python
     df.plot(kind="scatter", x="Year", y="Total Urban Population")
     plt.show()
     ```
   - Explain why `plt` is available even though `.plot()` is called on the DataFrame.

### Hints

- `kind="scatter"` selects a scatter plot.
- `x` and `y` should be column names in the DataFrame.
- `plt.show()` displays the current figure.
- `matplotlib.pyplot` is a module; `plt` is the alias chosen in the import statement.

### Code Template

```python
# EXERCISE 9 WORKSPACE
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("population_sales.csv")

# TODO: Create Total Urban Population

# Task 9.1
# TODO: Create scatter plot and show it

# Task 9.2
# TODO: Add x label, y label and title

# Task 9.3
# TODO: Create a line plot and a country-level bar plot

# Task 9.4
# TODO: Explain Pandas plotting vs Matplotlib pyplot
```

---

## Exercise 10: Build a Reusable Chunk-Processing Function

### Context

In the final exercise, you will combine the concepts into one reusable function. It will read a CSV in chunks, filter one country, calculate urban population, combine the matching rows, and plot the result.

### Tasks

1. **Task 10.1 — Define the function**

   - Define a function named `plot_country_urban_population(filename, country_code)`.
   - The function must accept a CSV filename and a country code as arguments.
2. **Task 10.2 — Read the file incrementally**

   - Inside the function, create a Pandas reader using `pd.read_csv(filename, chunksize=25)`.
   - Initialise an empty DataFrame named `data`.
3. **Task 10.3 — Process each chunk**

   - Loop over the reader.
   - Filter each chunk where `Country` equals the supplied `country_code`.
   - Use `zip()` to combine the `Total Population` and `Urban population (% of total)` columns.
   - Convert the zip object to a list.
   - Use a list comprehension to calculate integer urban population values.
   - Assign the result to a new `Total Urban Population` column.
4. **Task 10.4 — Combine the filtered rows**

   - Use `pd.concat()` to add the processed country rows to `data` during each loop iteration.
   - After the loop, plot `Year` against `Total Urban Population` using a scatter plot.
   - Add a chart title that includes the country code.
   - Display the chart.
5. **Task 10.5 — Call the function more than once**

   - Call your function for `"Portugal"`.
   - Call it again for `"Spain"`.
   - Call it again for `"France"`.
   - Explain why you do not need to duplicate the processing code for each country.

### Hints

- Use the function parameter `country_code` inside your Boolean filter, rather than hardcoding a country name.
- The `data` DataFrame must be initialised inside the function so each call starts with an empty result.
- The plotting code should run after the chunk loop finishes.
- If the filtered data is empty, consider printing a message rather than trying to plot it.

### Code Template

```python
# EXERCISE 10 WORKSPACE
import pandas as pd
import matplotlib.pyplot as plt

# Task 10.1
def plot_country_urban_population(filename, country_code):

    # Task 10.2
    # TODO: Create chunk reader and empty DataFrame

    # Task 10.3
    # TODO: Loop through chunks, filter country and calculate urban population

        # Task 10.4
        # TODO: Concatenate filtered chunk into data

    # TODO: Plot after the loop


# Task 10.5
# TODO: Call the function for Portugal, Spain and France
```

---

## Final Review: Explain the Concepts in Your Own Words

Before checking the solutions, try to answer these questions without running code.

1. What is the difference between an iterable, an iterator and a generator?
2. What does `yield` do that `return` does not?
3. Why does `next()` return a different value each time it is called on the same iterator?
4. What is the difference between `.read()`, `.readline()` and `.readlines()`?
5. What is the difference between a Pandas Series and a DataFrame?
6. What does `pd.read_csv()` return with and without `chunksize`?
7. What is the difference between a Boolean Series and a filtered DataFrame?
8. What does `zip()` return, and how can you inspect its values?
9. What is the difference between `tup[0]` and tuple unpacking?
10. Why does the urban population calculation multiply the percentage by `0.01`?
11. What does `pd.concat()` do?
12. What is the difference between `df.plot()` and `plt.show()`?
13. Why might you choose chunk processing instead of reading an entire CSV into one DataFrame?
14. Why is it useful to put a repeated data-processing workflow inside a function?

---

## Solutions & Verification Reference

Try the exercises first. The following reference contains one possible solution for each task. It is not the only valid way to solve every task.

```python
# =============================================================================
# SOLUTIONS REFERENCE
# =============================================================================

import pandas as pd
import matplotlib.pyplot as plt


# --- Exercise 1: Iterators and generators ---

cities = ["Lisbon", "Madrid", "Paris", "Berlin"]
city_iterator = iter(cities)
print(next(city_iterator))
print(next(city_iterator))
for city in city_iterator:
    print(city)

squared_numbers = (number ** 2 for number in range(1, 6))
print(type(squared_numbers))
print(next(squared_numbers))
print(next(squared_numbers))
for value in squared_numbers:
    print(value)

def generate_order_ids(limit):
    for order_id in range(1, limit + 1):
        yield order_id

for order_id in generate_order_ids(4):
    print(order_id)

def order_status():
    print("Preparing")
    yield "Order ready"
    print("Resuming")
    yield "Order dispatched"

status = order_status()
print(next(status))
print(next(status))


# --- Exercise 2: File handling ---

with open("population_sales.csv") as file:
    header = file.readline()
    print(header.strip())

with open("population_sales.csv") as file:
    file.readline()
    for line in file:
        print(line.strip())

with open("population_sales.csv") as file:
    content_string = file.read()

with open("population_sales.csv") as file:
    content_lines = file.readlines()

print(type(content_string))
print(type(content_lines))

line = "Portugal,2021,1000,60"
row = line.split(",")
print(row)
print(row[0])
print(row[1])


# --- Exercise 3: DataFrames and Series ---

df = pd.read_csv("population_sales.csv")
print(type(df))
print(df.shape)
print(df.head())

country_series = df["Country"]
country_frame = df[["Country"]]
print(type(country_series))
print(type(country_frame))

portugal_rows = df[df["Country"] == "Portugal"]
print(portugal_rows[["Year", "Total Population"]])
print(df.loc[0, "Country"])
print(df.iloc[0, 1])

country_list = df["Country"].tolist()
records = df.to_dict(orient="records")
print(records[0])


# --- Exercise 4: Boolean indexing ---

df = pd.read_csv("population_sales.csv")
is_portugal = df["Country"] == "Portugal"
print(is_portugal)
print(type(is_portugal))

portugal_rows = df[is_portugal]
print(portugal_rows)
print(type(portugal_rows))

portugal_since_2022 = df[
    (df["Country"] == "Portugal") & (df["Year"] >= 2022)
]
print(portugal_since_2022)

is_spain = df["Country"] == "Spain"
spain_rows = df[is_spain]
print(spain_rows["Total Population"])


# --- Exercise 5: zip and tuples ---

df = pd.read_csv("population_sales.csv")
population_pairs = zip(
    df["Total Population"],
    df["Urban population (% of total)"]
)
print(type(population_pairs))

population_list = list(population_pairs)
print(population_list[:3])

first_pair = population_list[0]
print(first_pair[0])
print(first_pair[1])

for total_population, urban_percentage in population_list:
    print(total_population, urban_percentage)

urban_population_indexing = [
    int(tup[0] * tup[1] * 0.01)
    for tup in population_list
]

urban_population_unpacking = [
    int(total * percentage * 0.01)
    for total, percentage in population_list
]

print(urban_population_indexing)
print(urban_population_unpacking)


# --- Exercise 6: List comprehensions and columns ---

df = pd.read_csv("population_sales.csv")
population_pairs = list(zip(
    df["Total Population"],
    df["Urban population (% of total)"]
))

df["Total Urban Population"] = [
    int(tup[0] * tup[1] * 0.01)
    for tup in population_pairs
]

df_unpacking = pd.read_csv("population_sales.csv")
df_unpacking["Total Urban Population"] = [
    int(total * percentage * 0.01)
    for total, percentage in zip(
        df_unpacking["Total Population"],
        df_unpacking["Urban population (% of total)"]
    )
]

print(df[[
    "Country", "Year", "Total Population",
    "Urban population (% of total)", "Total Urban Population"
]])
print(df["Total Urban Population"].dtype)

order_values_loop = []
for units, price in zip(df["Units"], df["UnitPrice"]):
    order_values_loop.append(units * price)

order_values_comprehension = [
    units * price
    for units, price in zip(df["Units"], df["UnitPrice"])
]
print(order_values_loop == order_values_comprehension)


# --- Exercise 7: Pandas chunk reader ---

full_df = pd.read_csv("large_sales.csv")
sales_reader = pd.read_csv("large_sales.csv", chunksize=20)
print(type(full_df))
print(type(sales_reader))

first_chunk = next(sales_reader)
print(first_chunk.shape)
print(first_chunk.head())

reader = pd.read_csv("large_sales.csv", chunksize=25)
chunk_count = 0
for chunk in reader:
    print(chunk.shape)
    chunk_count += 1
print("Number of chunks:", chunk_count)

for chunk in pd.read_csv("large_sales.csv", chunksize=30):
    chunk["Revenue"] = (
        chunk["Units"] * chunk["UnitPrice"] * (1 - chunk["Discount"])
    )
    print(chunk.head())


# --- Exercise 8: Aggregation and concatenation ---

country_counts = {}
for chunk in pd.read_csv("large_sales.csv", chunksize=15):
    for country in chunk["Country"]:
        if country in country_counts:
            country_counts[country] += 1
        else:
            country_counts[country] = 1

print(country_counts)

country_counts_get = {}
for chunk in pd.read_csv("large_sales.csv", chunksize=15):
    for country in chunk["Country"]:
        country_counts_get[country] = country_counts_get.get(country, 0) + 1

print(country_counts_get)

portugal_data = pd.DataFrame()
for chunk in pd.read_csv("large_sales.csv", chunksize=20):
    portugal_chunk = chunk[chunk["Country"] == "Portugal"]
    portugal_data = pd.concat([portugal_data, portugal_chunk])

print(portugal_data.shape)
print(portugal_data.head())


# --- Exercise 9: Visualisation ---

df = pd.read_csv("population_sales.csv")
df["Total Urban Population"] = [
    int(total * percentage * 0.01)
    for total, percentage in zip(
        df["Total Population"],
        df["Urban population (% of total)"]
    )
]

df.plot(
    kind="scatter",
    x="Year",
    y="Total Urban Population"
)
plt.xlabel("Year")
plt.ylabel("Urban population")
plt.title("Urban Population by Year")
plt.show()

df.plot(
    kind="line",
    x="Year",
    y="Total Urban Population"
)
plt.show()

country_totals = df.groupby("Country")["Total Urban Population"].sum()
country_totals.plot(kind="bar")
plt.show()


# --- Exercise 10: Reusable chunk-processing function ---

def plot_country_urban_population(filename, country_code):
    reader = pd.read_csv(filename, chunksize=25)
    data = pd.DataFrame()

    for chunk in reader:
        country_chunk = chunk[chunk["Country"] == country_code]

        population_pairs = list(zip(
            country_chunk["Total Population"],
            country_chunk["Urban population (% of total)"]
        ))

        country_chunk = country_chunk.copy()
        country_chunk["Total Urban Population"] = [
            int(tup[0] * tup[1] * 0.01)
            for tup in population_pairs
        ]

        data = pd.concat([data, country_chunk])

    if data.empty:
        print(f"No data found for {country_code}.")
        return

    data.plot(
        kind="scatter",
        x="Year",
        y="Total Urban Population"
    )
    plt.title(f"Urban Population — {country_code}")
    plt.show()


plot_country_urban_population("population_sales.csv", "Portugal")
plot_country_urban_population("population_sales.csv", "Spain")
plot_country_urban_population("population_sales.csv", "France")
```

---

## Quick Reference: The Most Important Syntax

| Concept                   | Syntax                                            |
| ------------------------- | ------------------------------------------------- |
| Create an iterator        | `iter(collection)`                              |
| Request next value        | `next(iterator)`                                |
| Generator function        | `def my_generator(): yield value`               |
| Generator expression      | `(expression for item in iterable)`             |
| Open file safely          | `with open(filename) as file:`                  |
| Read CSV normally         | `pd.read_csv(filename)`                         |
| Read CSV in chunks        | `pd.read_csv(filename, chunksize=1000)`         |
| Select a Series           | `df["column"]`                                  |
| Select a DataFrame column | `df[["column"]]`                                |
| Filter DataFrame rows     | `df[df["column"] == value]`                     |
| Combine columns           | `zip(column_a, column_b)`                       |
| Access tuple value        | `tup[0]`                                        |
| Unpack tuple              | `for first, second in pairs:`                   |
| List comprehension        | `[expression for item in iterable]`             |
| Combine DataFrames        | `pd.concat([df_a, df_b])`                       |
| Create scatter plot       | `df.plot(kind="scatter", x="x_col", y="y_col")` |
| Display plot              | `plt.show()`                                    |

**End of revision workbook.**
