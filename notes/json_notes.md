# JSON Notes

A complete guide: what JSON is, how it works, how to use it in Python, and how to fetch data from a file.

---

## Table of Contents

1. [What Is JSON?](#1-what-is-json)
2. [Why Is JSON Used?](#2-why-is-json-used)
3. [JSON Syntax](#3-json-syntax)
4. [JSON Data Types](#4-json-data-types)
5. [JSON vs Python Dictionary](#5-json-vs-python-dictionary)
6. [Python's json Module](#6-pythons-json-module)
7. [Fetching Data from a JSON File (Read)](#7-fetching-data-from-a-json-file-read)
8. [Writing Data to a JSON File (Write)](#8-writing-data-to-a-json-file-write)
9. [Accessing Nested JSON](#9-accessing-nested-json)
10. [Looping](#10-looping)
11. [Updating a JSON File](#11-updating-a-json-file)
12. [String vs File Functions](#12-string-vs-file-functions)
13. [Useful Options](#13-useful-options)
14. [Fetching JSON from an API](#14-fetching-json-from-an-api)
15. [Error Handling](#15-error-handling)
16. [Common Mistakes](#16-common-mistakes)
17. [Quick Summary](#17-quick-summary)

---

## 1. What Is JSON?

**JSON** stands for **JavaScript Object Notation**.

- It is a **text-based data format** that stores data as **key-value pairs**.
- Easy for humans to read and easy for computers to parse.
- It originated in JavaScript, but **almost every programming language** (Python, Java, C#, PHP, etc.) supports it.
- File extension: `.json`

Simple example:

```json
{
  "name": "Ali",
  "age": 21,
  "is_student": true
}
```

---

## 2. Why Is JSON Used?

| Use Case | Example |
|----------|---------|
| API responses | Getting data from a server (weather, GitHub, etc.) |
| Config files | Storing app settings |
| Data storage | Saving small amounts of data in a file |
| Data exchange | Sending data between different programs / languages |

---

## 3. JSON Syntax

Rules:

- Data is written as **key-value pairs**: `"key": value`
- **Keys must always use double quotes `" "`** (single quotes are not allowed)
- Items are separated by a **comma `,`**
- **Curly braces `{ }`** are for objects (dictionaries)
- **Square brackets `[ ]`** are for arrays (lists)
- **No comma after the last item** (trailing commas are not allowed)
- **Comments are not allowed**

```json
{
  "name": "Ali",
  "skills": ["Python", "SQL"],
  "address": {
    "city": "Mumbai",
    "pin": "400001"
  }
}
```

---

## 4. JSON Data Types

| JSON Type | Example |
|-----------|---------|
| String | `"hello"` |
| Number | `10`, `3.14`, `-5` |
| Boolean | `true`, `false` |
| Null | `null` |
| Object | `{"a": 1}` |
| Array | `[1, 2, 3]` |

> In JSON, `true`, `false` and `null` are **lowercase**.

---

## 5. JSON vs Python Dictionary

They look similar, but **they are not the same thing**.

| JSON | Python |
|------|--------|
| Object `{}` | `dict` |
| Array `[]` | `list` |
| String | `str` |
| Number (int) | `int` |
| Number (decimal) | `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

| Difference | JSON | Python dict |
|------------|------|-------------|
| Type | Text (string) format | A Python object |
| Quotes | Double `" "` only | Single or double |
| Boolean | `true` | `True` |
| Empty value | `null` | `None` |
| Use | Data exchange / storage | Inside a program |

---

## 6. Python's json Module

The `json` module is **built into Python**. No installation needed.

```python
import json
```

### The 4 Main Functions

| Function | Purpose | Direction |
|----------|---------|-----------|
| `json.loads()` | JSON **string** → Python object | String to Python |
| `json.dumps()` | Python object → JSON **string** | Python to String |
| `json.load()` | JSON **file** → Python object | File to Python |
| `json.dump()` | Python object → JSON **file** | Python to File |

**Memory trick:** the `s` stands for **string**. `loads` / `dumps` work with strings. `load` / `dump` work with files.

### Example: String to Python (`loads`)

```python
import json

text = '{"name": "Ali", "age": 21}'
data = json.loads(text)

print(data)           # {'name': 'Ali', 'age': 21}
print(type(data))     # <class 'dict'>
print(data["name"])   # Ali
```

### Example: Python to String (`dumps`)

```python
import json

data = {"name": "Ali", "age": 21, "is_student": True}
text = json.dumps(data)

print(text)           # {"name": "Ali", "age": 21, "is_student": true}
print(type(text))     # <class 'str'>
```

---

## 7. Fetching Data from a JSON File (Read)

### Step 1: Create a JSON file

File name: `data.json`

```json
{
  "name": "Ali",
  "age": 21,
  "skills": ["Python", "SQL", "Git"],
  "address": {
    "city": "Mumbai",
    "pin": "400001"
  }
}
```

### Step 2: Read the file in Python

```python
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
print(data["name"])     # Ali
print(data["skills"])   # ['Python', 'SQL', 'Git']
```

### Code Explanation

| Code | Meaning |
|------|---------|
| `import json` | Imports the json module |
| `open("data.json", "r", encoding="utf-8")` | Opens the file in read mode (`"r"`) |
| `with` | **Automatically closes** the file when done |
| `as file` | Stores the file object in the `file` variable |
| `json.load(file)` | Converts the file's JSON into a Python dict / list |

> Using `encoding="utf-8"` is good practice, otherwise Hindi or special characters can cause problems.

### File Paths

```python
open("data.json")                 # Same folder
open("folder/data.json")          # Subfolder
open(r"C:\Users\Ali\data.json")   # Full path (Windows, r = raw string)
```

---

## 8. Writing Data to a JSON File (Write)

```python
import json

data = {
    "name": "Ali",
    "age": 21,
    "skills": ["Python", "SQL"],
    "is_student": True
}

with open("output.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

| Mode | Meaning |
|------|---------|
| `"r"` | Read |
| `"w"` | Write (creates new, **deletes old content**) |
| `"a"` | Append (not recommended for JSON, can make the file invalid) |

`indent=4` saves the file in a neat (pretty) format.

---

## 9. Accessing Nested JSON

Assume `data.json` contains:

```json
{
  "name": "Ali",
  "skills": ["Python", "SQL", "Git"],
  "address": {
    "city": "Mumbai",
    "pin": "400001"
  },
  "projects": [
    {"title": "Weather App", "year": 2024},
    {"title": "Todo App", "year": 2025}
  ]
}
```

```python
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data["name"])                    # Ali
print(data["skills"][0])               # Python  (first item of the list)
print(data["address"]["city"])         # Mumbai  (dict inside a dict)
print(data["projects"][1]["title"])    # Todo App
```

### Safe Access: `.get()`

If a key doesn't exist, `data["email"]` raises a **KeyError**. Use `.get()` instead:

```python
print(data.get("email"))                  # None (no error)
print(data.get("email", "Not found"))     # Not found (default value)
```

---

## 10. Looping

```python
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Loop over a list
for skill in data["skills"]:
    print(skill)

# Loop over a list of dictionaries
for project in data["projects"]:
    print(project["title"], "-", project["year"])

# Loop over a dictionary's key-value pairs
for key, value in data.items():
    print(key, ":", value)
```

> This is where `.items()` is useful. It returns a dictionary's key-value pairs.

---

## 11. Updating a JSON File

You can't just add a line to a JSON file. The process is: **Read → Modify → Write**.

```python
import json

# 1. Read
with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# 2. Modify
data["age"] = 22                       # Change an existing value
data["email"] = "ali@example.com"      # Add a new key
data["skills"].append("Docker")        # Add an item to a list

# 3. Write
with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

### Example: Your API List Case

```python
import json

try:
    with open("apis.json", "r", encoding="utf-8") as file:
        apis = json.load(file)
except FileNotFoundError:
    apis = []                          # Start with an empty list if no file

name = input("API NAME > ")
link = input("API LINK > ")
apis.append({"name": name, "link": link})

with open("apis.json", "w", encoding="utf-8") as file:
    json.dump(apis, file, indent=4)
```

---

## 12. String vs File Functions

| Goal | Function | Example |
|------|----------|---------|
| Convert JSON text to Python | `json.loads(text)` | Raw API text |
| Convert Python to JSON text | `json.dumps(data)` | Printing / sending over network |
| Read a JSON file into Python | `json.load(file)` | `data.json` |
| Save Python to a JSON file | `json.dump(data, file)` | `output.json` |

---

## 13. Useful Options

| Option | Purpose | Example |
|--------|---------|---------|
| `indent=4` | Pretty format (4 spaces) | `json.dumps(data, indent=4)` |
| `sort_keys=True` | Sort keys alphabetically | `json.dumps(data, sort_keys=True)` |
| `ensure_ascii=False` | Keep Hindi / Unicode characters as they are | `json.dumps(data, ensure_ascii=False)` |
| `separators=(",", ":")` | Compact output (no extra spaces) | `json.dumps(data, separators=(",", ":"))` |

```python
data = {"naam": "अली", "city": "Mumbai"}

print(json.dumps(data))                          # {"naam": "\u0905\u0932\u0940", ...}
print(json.dumps(data, ensure_ascii=False))      # {"naam": "अली", ...}
```

### Pretty Print Example

```python
print(json.dumps(data, indent=4))
```

```json
{
    "naam": "अली",
    "city": "Mumbai"
}
```

---

## 14. Fetching JSON from an API

The `requests` library lets you call an API and get JSON data.

```python
import requests

response = requests.get("https://api.github.com", timeout=10)

if response.status_code == 200:
    data = response.json()        # Converts JSON straight to a Python dict
    print(data)
```

- `response.json()` works much like `json.loads(response.text)` internally.
- If the response is not valid JSON, it raises an error.

### Saving API Data to a File

```python
import json
import requests

response = requests.get("https://api.github.com", timeout=10)
data = response.json()

with open("github.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

---

## 15. Error Handling

| Error | When it occurs |
|-------|----------------|
| `FileNotFoundError` | File doesn't exist or the path is wrong |
| `json.JSONDecodeError` | Invalid JSON syntax (commas, quotes, etc.) |
| `KeyError` | Key not present in the dictionary |
| `IndexError` | Index out of range in a list |
| `TypeError` | Python object can't be converted to JSON (e.g. `set`, `datetime`) |

```python
import json

try:
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print(data["name"])

except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError as e:
    print("Invalid JSON:", e)
except KeyError as e:
    print("Key not found:", e)
```

> Note: `json.JSONDecodeError` is a subclass of `ValueError`.

### Saving Custom Objects (like datetime)

```python
import json
from datetime import datetime

data = {"time": datetime.now()}

print(json.dumps(data, default=str))   # Converts datetime to a string
```

---

## 16. Common Mistakes

| Wrong | Right | Reason |
|-------|-------|--------|
| `{'name': 'Ali'}` | `{"name": "Ali"}` | Single quotes are not allowed in JSON |
| `{"a": 1,}` | `{"a": 1}` | Trailing commas are not allowed |
| `{"ok": True}` | `{"ok": true}` | `true` is lowercase in JSON |
| `{"x": None}` | `{"x": null}` | JSON uses `null` |
| `{"a": 1} // comment` | Remove the comment | JSON has no comments |
| `json.load(text)` | `json.loads(text)` | Use `loads` for strings |
| `json.loads(file)` | `json.load(file)` | Use `load` for files |
| Open with `"w"`, then read | Read first, then write | `"w"` mode empties the file |
| `data["key"]` when key is missing | `data.get("key")` | Avoids KeyError |

> Python's `print(data)` shows single quotes (`{'name': 'Ali'}`). That is a **Python dict**, not JSON.

---

## 17. Quick Summary

```python
import json

# JSON string  -> Python
data = json.loads(text)

# Python       -> JSON string
text = json.dumps(data, indent=4)

# JSON file    -> Python
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Python       -> JSON file
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)
```

| Remember | |
|----------|--|
| JSON | A text format for storing / exchanging data |
| Keys | Always in double quotes |
| `load` / `dump` | Work with files |
| `loads` / `dumps` | Work with strings |
| Updating | Read → Modify → Write |
| Safe access | `.get()` and `try / except` |
