# Python Data Science Toolbox: Comprehensive Practical Exercises

This workbook is structured to run directly in your local VS Code environment. It reinforces core Python mechanisms: **iterables, iterators, string & dict methods, basic and nested list comprehensions, dictionary comprehensions with conditionals, stream processing (`zip`, `enumerate`), and memory-efficient pandas chunk processing**.

---

## Setup & Sample Data Generation

Run this setup snippet first in your environment to create dummy datasets and sample CSV files needed for the exercises.

```python
import os
import pandas as pd
import numpy as np

# Create sample sales CSV file for chunking exercises
np.random.seed(42)
n_rows = 120

sample_data = {
    "order_id": [f"ORD-{1000 + i}" for i in range(n_rows)],
    "region": np.random.choice(["EMEA", "APAC", "LATAM", "NA"], size=n_rows),
    "category": np.random.choice(["Hardware", "Software", "Cloud", "Consulting"], size=n_rows),
    "units": np.random.randint(1, 25, size=n_rows),
    "unit_price": np.random.uniform(50.0, 1200.0, size=n_rows).round(2),
    "discount": np.random.choice([0.0, 0.05, 0.1, 0.15, 0.2], size=n_rows)
}

df_sample = pd.DataFrame(sample_data)
df_sample.to_csv("sales_stream.csv", index=False)
print("Environment ready: 'sales_stream.csv' created.")
```

---

## Exercise 1: Iterators, The Iteration Protocol & Manual Traversal

### Context

In this exercise, you verify the low-level distinction between iterable collections and stateful iterators using `iter()`, `next()`, and exception handling.

### Tasks

1. **Task 1.1 — Manual Iteration Protocol**:

   * Given the list `servers = ["web-01", "web-02", "app-01", "db-01", "cache-01"]_stream`.
   * Create an explicit iterator named `server_stream` using `iter()`.
   * Use `next()` twice to retrieve the first two server names.
   * Write a `while True` loop that consumes the rest of `server_stream` using `next()` and handles `StopIteration` cleanly without crashing.
2. **Task 1.2 — Tracking Positions with `enumerate()`**:

   * Given the list of error logs:
     ```python
     error_logs = ["404_not_found", "200_ok", "500_internal_error", "403_forbidden", "502_bad_gateway"]
     ```
   * Use `enumerate()` starting at index `101` to loop over `error_logs`.
   * For each entry, print the string: `Log ID <id>: status flag is <log>`.
3. **Task 1.3 — Unpacking Multiple Streams with `zip()` and `zip(*)`**:

   * Given three distinct sequences:
     ```python
     metrics = ["cpu_usage", "memory_usage", "disk_io"]
     thresholds = [85, 90, 75]
     units = ["%", "%", "MB/s"]
     ```
   * Use `zip()` to combine them into a list of tuples named `alerts_config`.
   * Iterate over `alerts_config` using tuple unpacking: `for metric, limit, unit in alerts_config:` and print formatted threshold alerts.
   * Use the `*` operator on `alerts_config` inside `zip(*...)` to unpack the records back into three distinct tuples: `unzipped_metrics`, `unzipped_thresholds`, and `unzipped_units`.

### Code Template

```python
# EXERCISE 1 WORKSPACE

# Task 1.1
servers = ["web-01", "web-02", "app-01", "db-01", "cache-01"]
# TODO: Create iterator and implement the while loop with try/except StopIteration

# Task 1.2
error_logs = ["404_not_found", "200_ok", "500_internal_error", "403_forbidden", "502_bad_gateway"]
# TODO: Enumerate with start=101

# Task 1.3
metrics = ["cpu_usage", "memory_usage", "disk_io"]
thresholds = [85, 90, 75]
units = ["%", "%", "MB/s"]
# TODO: Zip together, iterate with unpacking, then unzip using zip(*)
```

---

## Exercise 2: Object Methods (Strings, Dictionaries, and Lists)

### Context

Methods are functions bound to objects. This exercise tests your grasp of dictionary safety methods (`.get()`, `.pop()`, `.items()`), list mutability pitfalls, and string cleanup.

### Tasks

1. **Task 2.1 — Safe Dictionary Ingestion**:

   * You receive a raw dictionary with incomplete server configs:
     ```python
     raw_node = {"hostname": "prod-api-01", "ip": "10.0.4.12", "status": "active"}
     ```
   * Extract the key `"cluster"` using `.get()`, providing a default fallback of `"unassigned"`.
   * Extract and remove the key `"status"` using `.pop()`, saving the value to `current_status`.
   * Iterate through the remaining pairs using `.items()`, printing key-value pairs formatted as uppercase strings.
2. **Task 2.2 — String Sanitization**:

   * Given the messy customer IDs:
     ```python
     raw_cust_ids = ["  USR-8921_EU  ", "usr-3411_na", " Usr-9012_APAC  ", "USR-0012_emea  "]
     ```
   * Clean each string: strip whitespace, convert to all-uppercase, and replace `"_"` with `"-"`.
   * Solve this first with a standard `for` loop, then rewrite it as a one-line list comprehension.
3. **Task 2.3 — List Mutation Verification**:

   * Given `base_tags = ["security", "audit", "compliance"]`.
   * Demonstrate why writing `sorted_tags = base_tags.sort()` is a bug.
   * Write the correct approach to create a new sorted list without modifying `base_tags` in place, versus the correct way to modify `base_tags` in place.

### Code Template

```python
# EXERCISE 2 WORKSPACE

# Task 2.1
raw_node = {"hostname": "prod-api-01", "ip": "10.0.4.12", "status": "active"}
# TODO: Implement .get(), .pop(), and .items() iteration

# Task 2.2
raw_cust_ids = ["  USR-8921_EU  ", "usr-3411_na", " Usr-9012_APAC  ", "USR-0012_emea  "]
# TODO: Write cleanup loop, then list comprehension equivalent

# Task 2.3
base_tags = ["security", "audit", "compliance"]
# TODO: Contrast base_tags.sort() with sorted(base_tags)
```

---

## Exercise 3: List Comprehensions with Conditionals & Nested Lists

### Context

List comprehensions provide concise syntax for filtering and transforming collections. Nested comprehensions are common in matrix operations and multi-tier data cleaning.

### Tasks

1. **Task 3.1 — Single-Loop Conditional Comprehension**:

   * Given the transaction ledger:
     ```python
     transactions = [1200.50, -45.00, 300.00, -120.25, 5500.00, -850.00, 42.10]
     ```
   * Create a new list `high_credits` containing only positive transactions greater than `500.00`, with an added 5% fee calculated directly inside the output expression.
2. **Task 3.2 — If-Else in the Output Expression**:

   * Use the same `transactions` list.
   * Construct a list comprehension named `txn_labels` that assigns:
     * `"LARGE_CREDIT"` if `amt >= 1000`
     * `"STANDARD_CREDIT"` if `0 < amt < 1000`
     * `"DEBIT"` if `amt <= 0`
   * *Hint:* Syntax for multiple conditions in output expression:
     `[A if cond1 else (B if cond2 else C) for x in iterable]`
3. **Task 3.3 — Nested List Comprehension (Matrix Transformation)**:

   * Given a 3x3 grid of coordinate readings:
     ```python
     grid = [
         [10, 20, 30],
         [40, 50, 60],
         [70, 80, 90]
     ]
     ```
   * Using a nested list comprehension, create a new 3x3 matrix where each value is normalized by dividing by `10.0`.
   * Using a nested list comprehension, transpose the matrix (swap rows with columns) without importing external libraries.

### Code Template

```python
# EXERCISE 3 WORKSPACE

# Task 3.1
transactions = [1200.50, -45.00, 300.00, -120.25, 5500.00, -850.00, 42.10]
# TODO: List comprehension with 'if' filter at the end

# Task 3.2
# TODO: List comprehension with ternary if/else before the 'for' loop

# Task 3.3
grid = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
# TODO: Normalized nested grid, then transposed nested grid
```

---

## Exercise 3a: Step-by-Step 2D Matrix & Nested Comprehension Mastery

### Context

Nested list comprehensions and matrix operations can feel overwhelming when tackled all at once. This micro-ladder breaks the concepts down into 10 incremental steps—from single-element variable indexing to full matrix transposition.

### Tasks

1. **Task 3a.1 — 1D Indexing with Static Integer**:
   * Given `row = [10, 20, 30]`. Access and print the first element using index `0`.
2. **Task 3a.2 — 1D Indexing with a Variable**:
   * Given `row = [10, 20, 30]`. Create a variable `col_idx = 1`. Access and print `row[col_idx]`. Then reassign `col_idx = 2` and print again.
3. **Task 3a.3 — 2D Matrix Direct Indexing (`grid[r][c]`)**:
   * Given:
     ```python
     grid = [
         [10, 20, 30],
         [40, 50, 60],
         [70, 80, 90]
     ]
     ```
   * Retrieve the center number `50` using `grid[1][1]`. Retrieve the bottom-left number `70` using row 2, col 0.
4. **Task 3a.4 — Iterating Over Rows**:
   * Write a simple loop: `for row in grid:` and print each row to verify that each item in `grid` is itself a 1D list.
5. **Task 3a.5 — Extracting Column 0 with a Manual Loop**:
   * Initialize `col_0 = []`.
   * Loop through `grid` and append `row[0]` to `col_0`. Print `col_0` (expected: `[10, 40, 70]`).
6. **Task 3a.6 — Extracting Any Column with Variable Index `c`**:
   * Set `c = 1`. Initialize `col_c = []`.
   * Loop through `grid` and append `row[c]`. Verify it gives Column 1 (`[20, 50, 80]`).
7. **Task 3a.7 — Single-Column List Comprehension**:
   * Convert Task 3a.6 into a one-line list comprehension for `c = 2`:
     `col_2 = [row[c] for row in grid]`. Print `col_2` (`[30, 60, 90]`).
8. **Task 3a.8 — Full Transpose Using Plain Nested For-Loops**:
   * Initialize `transposed = []`.
   * Write an outer loop over column indices `for c in range(3):`.
   * Inside, build a column list using an inner loop over rows, and append that column to `transposed`. Print `transposed`.
9. **Task 3a.9 — Transforming Elements (Preserving 2D Shape)**:
   * Using a nested list comprehension, create a new 3x3 matrix where each value in `grid` is doubled (`val * 2`).
   * Syntax blueprint: `[[val * 2 for val in row] for row in grid]`.
10. **Task 3a.10 — Full Transpose with Nested List Comprehension**:
    * Combine the inner column comprehension with the outer index loop into a single line:
      `transposed = [[row[c] for row in grid] for c in range(3)]`.
    * Verify that the result matches `[[10, 40, 70], [20, 50, 80], [30, 60, 90]]`.

### Code Template

```python
# EXERCISE 3a WORKSPACE

grid = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# Task 3a.1: Static indexing on a single row
# Task 3a.2: Variable indexing row[col_idx]
# Task 3a.3: 2D indexing grid[r][c]
# Task 3a.4: Row loop
# Task 3a.5: Manual loop extracting col 0
# Task 3a.6: Manual loop extracting col c
# Task 3a.7: 1D comprehension extracting col 2
# Task 3a.8: Traditional nested loops building transpose
# Task 3a.9: Nested comprehension: doubling elements
# Task 3a.10: Nested comprehension: full transpose
```

---

## Exercise 4: Dictionary Comprehensions & Data Restructuring

### Context

Dictionary comprehensions (`{key_expr: val_expr for item in iterable}`) are useful for building hash maps, frequency tables, and lookup indexes from parallel lists.

### Tasks

1. **Task 4.1 — Parallel Sequence Mapping**:

   * Given two lists:
     ```python
     feature_names = ["latency_ms", "throughput_rps", "error_rate", "active_connections"]
     feature_values = [42.1, 1420.0, 0.002, 120]
     ```
   * Using `zip()` inside a dictionary comprehension, build a dictionary named `telemetry_map` where the keys are feature names and the values are the corresponding numbers.
2. **Task 4.2 — Dictionary Inversion & Filtering**:

   * Given the lookup dictionary:
     ```python
     port_service_map = {
         80: "HTTP",
         443: "HTTPS",
         22: "SSH",
         21: "FTP",
         3306: "MySQL",
         8080: "HTTP_ALT"
     }
     ```
   * Write a dictionary comprehension that inverts the dictionary (service name becomes the key, port number becomes the value), but only include services whose port number is strictly greater than `100`.
3. **Task 4.3 — Frequency Table via Comprehension**:

   * Given the raw list of response codes:
     ```python
     http_codes = ["200", "200", "404", "500", "200", "404", "200", "503", "401", "200"]
     ```
   * Using `set(http_codes)` and a dictionary comprehension, compute the frequency table mapping each unique code to its count (`http_codes.count(...)`).

### Code Template

```python
# EXERCISE 4 WORKSPACE

# Task 4.1
feature_names = ["latency_ms", "throughput_rps", "error_rate", "active_connections"]
feature_values = [42.1, 1420.0, 0.002, 120]
# TODO: Dict comprehension using zip()

# Task 4.2
port_service_map = {
    80: "HTTP", 443: "HTTPS", 22: "SSH",
    21: "FTP", 3306: "MySQL", 8080: "HTTP_ALT"
}
# TODO: Invert key-value pairs with filter port > 100

# Task 4.3
http_codes = ["200", "200", "404", "500", "200", "404", "200", "503", "401", "200"]
# TODO: Frequency dict comprehension over set(http_codes)
```

---

## Exercise 5: Pandas Chunk-Based Iteration & Data Aggregation

### Context

Real datasets often exceed working memory. `pd.read_csv()` with the `chunksize` parameter converts tabular ingestion from an eager batch load into an iterator that yields smaller `DataFrame` chunks.

### Tasks

1. **Task 5.1 — Reading with `chunksize`**:

   * Inspect the `sales_stream.csv` created during setup.
   * Open the file using `pd.read_csv("sales_stream.csv", chunksize=25)`.
   * Verify using Python's `type()` that the returned object is a `TextFileReader` iterator, not a standard DataFrame.
   * Use `next()` once to manually inspect the first chunk and print its `.shape`.
2. **Task 5.2 — Accumulating Frequencies Across Chunks**:

   * Initialize an empty dictionary: `regional_orders = {}`.
   * Loop through each chunk of `sales_stream.csv` (using `chunksize=20`).
   * Inside the outer loop, write an inner loop over `chunk["region"]`.
   * Increment the counts in `regional_orders` so that it accumulates total orders per region across all chunks.
3. **Task 5.3 — Financial Aggregation with Comprehensions**:

   * Re-read `sales_stream.csv` in chunks of `30`.
   * For each chunk, calculate the total net revenue for each row using list comprehension:

     $$
     \text{net\_revenue} = \text{units} \times \text{unit\_price} \times (1 - \text{discount})
     $$

     *Hint:* Use `zip(chunk["units"], chunk["unit_price"], chunk["discount"])`.
   * Keep a running total of the global net revenue across the whole file.

### Code Template

```python
# EXERCISE 5 WORKSPACE
import pandas as pd

# Task 5.1
# TODO: Inspect type of pd.read_csv(..., chunksize=25) and call next() once

# Task 5.2
regional_orders = {}
# TODO: Outer loop over chunk iterator, inner loop over chunk['region']

# Task 5.3
total_global_revenue = 0.0
# TODO: Loop over chunks of 30, compute row revenues via list comprehension over zip(), accumulate total
```

---

## Solutions & Verification Reference

Verify your implementations against these standard solutions.

```python
# ==============================================================================
# SOLUTIONS REFERENCE
# ==============================================================================

# --- Exercise 1 Solutions ---
servers = ["web-01", "web-02", "app-01", "db-01", "cache-01"]
server_stream = iter(servers)
print(next(server_stream))
print(next(server_stream))

while True:
    try:
        s = next(server_stream)
        print("Consumed:", s)
    except StopIteration:
        print("Server stream fully exhausted.")
        break

error_logs = ["404_not_found", "200_ok", "500_internal_error", "403_forbidden", "502_bad_gateway"]
for log_id, log in enumerate(error_logs, start=101):
    print(f"Log ID {log_id}: status flag is {log}")

metrics = ["cpu_usage", "memory_usage", "disk_io"]
thresholds = [85, 90, 75]
units = ["%", "%", "MB/s"]
alerts_config = list(zip(metrics, thresholds, units))
for metric, limit, unit in alerts_config:
    print(f"Alert: {metric} threshold is {limit} {unit}")

unzipped_metrics, unzipped_thresholds, unzipped_units = zip(*alerts_config)


# --- Exercise 2 Solutions ---
raw_node = {"hostname": "prod-api-01", "ip": "10.0.4.12", "status": "active"}
cluster = raw_node.get("cluster", "unassigned")
current_status = raw_node.pop("status", "unknown")
for k, v in raw_node.items():
    print(f"{k.upper()} => {str(v).upper()}")

raw_cust_ids = ["  USR-8921_EU  ", "usr-3411_na", " Usr-9012_APAC  ", "USR-0012_emea  "]
clean_cust_ids = [cid.strip().upper().replace("_", "-") for cid in raw_cust_ids]

base_tags = ["security", "audit", "compliance"]
# Safe out-of-place sort:
new_sorted_tags = sorted(base_tags)
# In-place sort (does not reassign):
base_tags.sort()


# --- Exercise 3 Solutions ---
transactions = [1200.50, -45.00, 300.00, -120.25, 5500.00, -850.00, 42.10]
high_credits = [amt * 1.05 for amt in transactions if amt > 500.0]

txn_labels = [
    "LARGE_CREDIT" if amt >= 1000
    else ("STANDARD_CREDIT" if amt > 0 else "DEBIT")
    for amt in transactions
]

grid = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
normalized_grid = [[val / 10.0 for val in row] for row in grid]
transposed_grid = [[row[i] for row in grid] for i in range(len(grid[0]))]


# --- Exercise 4 Solutions ---
feature_names = ["latency_ms", "throughput_rps", "error_rate", "active_connections"]
feature_values = [42.1, 1420.0, 0.002, 120]
telemetry_map = {k: v for k, v in zip(feature_names, feature_values)}

port_service_map = {80: "HTTP", 443: "HTTPS", 22: "SSH", 21: "FTP", 3306: "MySQL", 8080: "HTTP_ALT"}
service_to_port = {service: port for port, service in port_service_map.items() if port > 100}

http_codes = ["200", "200", "404", "500", "200", "404", "200", "503", "401", "200"]
code_frequencies = {code: http_codes.count(code) for code in set(http_codes)}


# --- Exercise 5 Solutions ---
reader = pd.read_csv("sales_stream.csv", chunksize=25)
print("Type of chunked reader:", type(reader))
first_chunk = next(reader)
print("First chunk shape:", first_chunk.shape)

regional_orders = {}
for chunk in pd.read_csv("sales_stream.csv", chunksize=20):
    for reg in chunk["region"]:
        regional_orders[reg] = regional_orders.get(reg, 0) + 1

total_global_revenue = 0.0
for chunk in pd.read_csv("sales_stream.csv", chunksize=30):
    chunk_revenues = [
        u * p * (1 - d)
        for u, p, d in zip(chunk["units"], chunk["unit_price"], chunk["discount"])
    ]
    total_global_revenue += sum(chunk_revenues)

print("Regional Counts:", regional_orders)
print(f"Total Global Revenue: ${total_global_revenue:,.2f}")
```
