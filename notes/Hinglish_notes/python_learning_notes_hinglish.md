# Python Learning Notes (Hinglish)

Ye quick-reference guide hai jisme exceptions, string methods, `global` keyword, list creation, aur `tabulate` aur `yaspin` libraries cover ki gayi hain.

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

- Ye `requests` library ki base exception class hai.
- Request se related saare errors handle karne ke liye use hota hai (connection error, timeout, invalid URL, etc.).

```python
import requests

try:
    response = requests.get("https://example.com")
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```

---

## 2. Comparison Symbols

| Symbol | Matlab |
|--------|--------|
| `>` | Greater than (se bada) |
| `<` | Less than (se chhota) |

---

## 3. String Methods

| Method | Kaam |
|--------|------|
| `.items()` | Dictionary ke key-value pairs return karta hai (ye dict method hai, string method nahi) |
| `ljust()` | String ko left align karta hai |
| `center()` | String ko center align karta hai |
| `rjust()` | String ko right align karta hai |

`ljust()`, `center()` aur `rjust()` string methods hain, jo mostly table alignment ke liye use hote hain.

```python
print("Name".ljust(10) + "|")    # Name      |
print("Name".center(10) + "|")   #    Name   |
print("Name".rjust(10) + "|")    #       Name|
```

---

## 4. Global Keyword

- `global` ki help se function ke andar se global variable ko modify kar sakte ho (ya variable ko global declare kar sakte ho).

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

### Method 2: Short version

```python
apis = [[input("API NAME > "), input("API LINK > ")]]
```

---

## 6. Tabulate Library

### Import

```python
from tabulate import tabulate
```

- `from tabulate` - module ko point karta hai.
- `import tabulate` - us module ka `tabulate()` function import karta hai.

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
| `simple` | Simple aur readable table |
| `plain` | Bina borders ke |
| `github` | Markdown table |
| `pipe` | Pipe-separated table |
| `orgtbl` | Emacs org-mode table |
| `rounded_grid` | Rounded borders |
| `double_grid` | Double-line borders |

---

## 7. Yaspin Library

Terminal mein loading spinner dikhane ke liye library.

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

| Code | Matlab |
|------|--------|
| `yaspin()` | Spinner create karta hai |
| `text` | Loading message display karta hai |
| `as spinner` | Spinner object ko variable mein store karta hai |
| `with` | Context manager, jo spinner ko automatically start/stop karta hai |
| `spinner.ok()` | Success indicator show karta hai |

### Important Methods

| Method | Kaam |
|--------|------|
| `spinner.ok()` | Success indicator |
| `spinner.fail()` | Failure indicator |
| `spinner.warn()` | Warning indicator |
| `spinner.info()` | Information indicator |
| `spinner.stop()` | Spinner stop karta hai |
| `spinner.start()` | Spinner start karta hai |
| `spinner.write()` | Spinner ke saath message print karta hai |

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

Python terminal applications mein rich text, colors, tables, progress bars aur professional dashboards banane ke liye library.
