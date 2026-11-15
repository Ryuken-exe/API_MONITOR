# Python Learning Notes

A quick-reference guide covering exceptions, string methods, the `global` keyword, list creation, and the `tabulate` and `yaspin` libraries.

---

## Table of Contents

1. [Requests Exception](#1-requests-exception)
2. [Comparison Symbols](#2-comparison-symbols)
3. [String Methods](#3-string-methods)
4. [Global Keyword](#4-global-keyword)
5. [API List Creation](#5-api-list-creation)
6. [Tabulate Library](#6-tabulate-library)
7. [Yaspin Library](#7-yaspin-library)
8. [Next Topic](#8-next-topic)

---

## 1. Requests Exception

```python
requests.exceptions.RequestException
```

- Base exception class of the `requests` library.
- Used to handle all request-related errors (connection errors, timeouts, invalid URLs, etc.).

```python
import requests

try:
    response = requests.get("https://example.com")
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```

---

## 2. Comparison Symbols

| Symbol | Meaning |
|--------|---------|
| `>` | Greater than |
| `<` | Less than |

---

## 3. String Methods

| Method | Purpose |
|--------|---------|
| `.items()` | Returns key-value pairs of a dictionary (dict method, not a string method) |
| `ljust()` | Left-align a string |
| `center()` | Center-align a string |
| `rjust()` | Right-align a string |

`ljust()`, `center()` and `rjust()` are string methods commonly used for aligning table output.

```python
print("Name".ljust(10) + "|")    # Name      |
print("Name".center(10) + "|")   #    Name   |
print("Name".rjust(10) + "|")    #       Name|
```

---

## 4. Global Keyword

- `global` lets you modify a global variable from inside a function (or declare a variable as global).

```python
count = 0

def increment():
    global count
    count += 1

increment()
print(count)  # 1
```

---

## 5. API List Creation

### Method 1: Step by step

```python
apis = []

name = input("ENTER YOUR API NAME > ")
link = input("ENTER YOUR API LINK > ")

apis.append([name, link])
```

### Method 2: Shorter version

```python
apis = [[input("API NAME > "), input("API LINK > ")]]
```

---

## 6. Tabulate Library

### Import

```python
from tabulate import tabulate
```

- `from tabulate` - the module.
- `import tabulate` - the function from that module.

### Syntax

```python
tabulate(data, headers, tablefmt)
```

### Example

```python
from tabulate import tabulate

apis = [["GitHub", "https://api.github.com"], ["Joke", "https://v2.jokeapi.dev"]]
print(tabulate(apis, headers=["Name", "Link"], tablefmt="grid"))
```

### Important Table Formats

| Format | Description |
|--------|-------------|
| `grid` | Box-style table |
| `fancy_grid` | Unicode box-style table |
| `simple` | Simple readable table |
| `plain` | No borders |
| `github` | Markdown table |
| `pipe` | Pipe-separated table |
| `orgtbl` | Emacs org-mode table |
| `rounded_grid` | Rounded borders |
| `double_grid` | Double-line borders |

---

## 7. Yaspin Library

A library for showing loading spinners in the terminal.

### Import

```python
from yaspin import yaspin
```

### Basic Syntax

```python
from yaspin import yaspin
import time

with yaspin(text="Loading...") as spinner:
    time.sleep(3)
    spinner.ok("✔")
```

### Explanation

| Code | Meaning |
|------|---------|
| `yaspin()` | Creates a spinner |
| `text` | Loading message to display |
| `as spinner` | Stores the spinner object in a variable |
| `with` | Context manager that handles start/stop automatically |
| `spinner.ok()` | Shows a success indicator |

### Important Methods

| Method | Purpose |
|--------|---------|
| `spinner.ok()` | Success indicator |
| `spinner.fail()` | Failure indicator |
| `spinner.warn()` | Warning indicator |
| `spinner.info()` | Information indicator |
| `spinner.stop()` | Stops the spinner |
| `spinner.start()` | Starts the spinner |
| `spinner.write()` | Prints a message alongside the spinner |

```python
with yaspin(text="Processing...") as spinner:
    time.sleep(2)
    spinner.ok("✔ Done!")
```

### Spinner Colors

```python
with yaspin(text="Loading...", color="cyan"):
    time.sleep(2)
```

Available colors: `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white`, `default`

---

## 8. Next Topic

### Rich

A Python library for building rich terminal applications: colored text, tables, progress bars, and professional dashboards.

## 9. 

## exit()

Exit() function

1. __file__
Ye current Python file ka path batata hai.

Example: module.py ka location.

2. os.path.dirname()
- Ye file ke path se uski directory ka path deta hai.

3. os.path.join()
Ye do paths ko properly join karta hai.

Isse correct file path create hota hai.
