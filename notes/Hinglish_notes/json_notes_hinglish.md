# JSON Notes (Hinglish)

Complete guide: JSON kya hai, kaise kaam karta hai, Python mein kaise use karte hain, aur file se data kaise fetch karte hain.

---

## Table of Contents

1. [JSON Kya Hai?](#1-json-kya-hai)
2. [JSON Kyun Use Hota Hai?](#2-json-kyun-use-hota-hai)
3. [JSON Ka Syntax](#3-json-ka-syntax)
4. [JSON Data Types](#4-json-data-types)
5. [JSON vs Python Dictionary](#5-json-vs-python-dictionary)
6. [Python ka json Module](#6-python-ka-json-module)
7. [JSON File se Data Fetch Karna (Read)](#7-json-file-se-data-fetch-karna-read)
8. [JSON File mein Data Likhna (Write)](#8-json-file-mein-data-likhna-write)
9. [Nested JSON se Data Nikalna](#9-nested-json-se-data-nikalna)
10. [Loop Lagana](#10-loop-lagana)
11. [JSON File Update Karna](#11-json-file-update-karna)
12. [String aur File Functions ka Difference](#12-string-aur-file-functions-ka-difference)
13. [Useful Options](#13-useful-options)
14. [API se JSON Fetch Karna](#14-api-se-json-fetch-karna)
15. [Error Handling](#15-error-handling)
16. [Common Mistakes](#16-common-mistakes)
17. [Quick Summary](#17-quick-summary)

---

## 1. JSON Kya Hai?

**JSON** ka full form hai **JavaScript Object Notation**.

- Ye ek **text-based data format** hai jisme data **key-value pairs** ki form mein store hota hai.
- Insaan ke liye padhna aasaan hai, aur computer ke liye parse karna aasaan hai.
- Ye JavaScript se aaya hai, par ab **almost har programming language** (Python, Java, C#, PHP, etc.) isse support karti hai.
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

## 2. JSON Kyun Use Hota Hai?

| Use Case | Example |
|----------|---------|
| API response | Server se data lena (weather, GitHub, etc.) |
| Config files | App ki settings store karna |
| Data storage | Chhota data file mein save karna |
| Data exchange | Do alag programs / languages ke beech data bhejna |

---

## 3. JSON Ka Syntax

Rules:

- Data **key-value pairs** mein hota hai: `"key": value`
- **Keys hamesha double quotes `" "`** mein hoti hain (single quotes allowed nahi)
- Data ko **comma `,`** se alag karte hain
- **Curly braces `{ }`** object (dictionary) ke liye
- **Square brackets `[ ]`** array (list) ke liye
- **Last item ke baad comma nahi** lagta (trailing comma not allowed)
- **Comments allowed nahi** hain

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

> JSON mein `true`, `false`, `null` **lowercase** hote hain.

---

## 5. JSON vs Python Dictionary

Dekhne mein similar lagte hain, par **dono same nahi hain**.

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
| Type | Text (string) format | Python ka object |
| Quotes | Sirf double `" "` | Single ya double dono |
| Boolean | `true` | `True` |
| Empty value | `null` | `None` |
| Use | Data exchange / storage | Program ke andar |

---

## 6. Python ka json Module

Python mein `json` module **built-in** hai, alag se install nahi karna padta.

```python
import json
```

### 4 Main Functions

| Function | Kaam | Direction |
|----------|------|-----------|
| `json.loads()` | JSON **string** → Python object | String se Python |
| `json.dumps()` | Python object → JSON **string** | Python se String |
| `json.load()` | JSON **file** → Python object | File se Python |
| `json.dump()` | Python object → JSON **file** | Python se File |

**Yaad rakhne ka trick:** `s` ka matlab **string**. `loads` / `dumps` = string ke saath. `load` / `dump` = file ke saath.

### Example: String se Python (`loads`)

```python
import json

text = '{"name": "Ali", "age": 21}'
data = json.loads(text)

print(data)           # {'name': 'Ali', 'age': 21}
print(type(data))     # <class 'dict'>
print(data["name"])   # Ali
```

### Example: Python se String (`dumps`)

```python
import json

data = {"name": "Ali", "age": 21, "is_student": True}
text = json.dumps(data)

print(text)           # {"name": "Ali", "age": 21, "is_student": true}
print(type(text))     # <class 'str'>
```

---

## 7. JSON File se Data Fetch Karna (Read)

### Step 1: JSON file banao

File ka naam: `data.json`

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

### Step 2: Python se file read karo

```python
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
print(data["name"])     # Ali
print(data["skills"])   # ['Python', 'SQL', 'Git']
```

### Code ka Explanation

| Code | Matlab |
|------|--------|
| `import json` | json module import karta hai |
| `open("data.json", "r", encoding="utf-8")` | File ko read mode (`"r"`) mein kholta hai |
| `with` | File kaam khatam hone par **automatically close** kar deta hai |
| `as file` | File object ko `file` variable mein rakhta hai |
| `json.load(file)` | File ke JSON ko Python dict / list mein convert karta hai |

> `encoding="utf-8"` lagana achhi practice hai, warna Hindi ya special characters mein problem aa sakti hai.

### File ka Path

```python
open("data.json")                 # Same folder mein
open("folder/data.json")          # Subfolder mein
open(r"C:\Users\Ali\data.json")   # Full path (Windows, r = raw string)
```

---

## 8. JSON File mein Data Likhna (Write)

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

| Mode | Matlab |
|------|--------|
| `"r"` | Read (padhna) |
| `"w"` | Write (naya likhna, **purana data delete ho jaata hai**) |
| `"a"` | Append (JSON ke liye recommended nahi, file invalid ho sakti hai) |

`indent=4` file ko sundar (pretty) format mein save karta hai.

---

## 9. Nested JSON se Data Nikalna

Maan lo `data.json` ye hai:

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
print(data["skills"][0])               # Python  (list ka pehla item)
print(data["address"]["city"])         # Mumbai  (dict ke andar dict)
print(data["projects"][1]["title"])    # Todo App
```

### Safe Access: `.get()`

Agar key exist na kare to `data["email"]` **KeyError** deta hai. `.get()` use karo:

```python
print(data.get("email"))                  # None (error nahi aata)
print(data.get("email", "Not found"))     # Not found (default value)
```

---

## 10. Loop Lagana

```python
import json

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# List par loop
for skill in data["skills"]:
    print(skill)

# List of dictionaries par loop
for project in data["projects"]:
    print(project["title"], "-", project["year"])

# Dictionary ke key-value par loop
for key, value in data.items():
    print(key, ":", value)
```

> Yaha `.items()` kaam aata hai, ye dictionary ke key-value pairs deta hai.

---

## 11. JSON File Update Karna

JSON file mein seedha ek line add nahi kar sakte. Process hota hai: **Read → Modify → Write**.

```python
import json

# 1. Read
with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# 2. Modify
data["age"] = 22                       # Existing value change
data["email"] = "ali@example.com"      # Nayi key add
data["skills"].append("Docker")        # List mein item add

# 3. Write
with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

### Example: Aapka API List Wala Case

```python
import json

try:
    with open("apis.json", "r", encoding="utf-8") as file:
        apis = json.load(file)
except FileNotFoundError:
    apis = []                          # File nahi mili to khali list se start

name = input("API NAME > ")
link = input("API LINK > ")
apis.append({"name": name, "link": link})

with open("apis.json", "w", encoding="utf-8") as file:
    json.dump(apis, file, indent=4)
```

---

## 12. String aur File Functions ka Difference

| Chahiye | Function | Example |
|---------|----------|---------|
| JSON text string ko Python mein badalna | `json.loads(text)` | API ka raw text |
| Python ko JSON string mein badalna | `json.dumps(data)` | Print / network pe bhejna |
| JSON file ko Python mein padhna | `json.load(file)` | `data.json` |
| Python ko JSON file mein save karna | `json.dump(data, file)` | `output.json` |

---

## 13. Useful Options

| Option | Kaam | Example |
|--------|------|---------|
| `indent=4` | Pretty format (4 spaces) | `json.dumps(data, indent=4)` |
| `sort_keys=True` | Keys ko alphabetical order mein | `json.dumps(data, sort_keys=True)` |
| `ensure_ascii=False` | Hindi / Unicode characters ko waise hi rakhna | `json.dumps(data, ensure_ascii=False)` |
| `separators=(",", ":")` | Compact output (extra spaces nahi) | `json.dumps(data, separators=(",", ":"))` |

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

## 14. API se JSON Fetch Karna

`requests` library se API call karke JSON data milta hai.

```python
import requests

response = requests.get("https://api.github.com", timeout=10)

if response.status_code == 200:
    data = response.json()        # JSON ko seedha Python dict mein convert
    print(data)
```

- `response.json()` internally `json.loads(response.text)` jaisa kaam karta hai.
- Agar response valid JSON nahi hai to error aata hai.

### API Data ko File mein Save Karna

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

| Error | Kab aata hai |
|-------|--------------|
| `FileNotFoundError` | File exist nahi karti ya path galat hai |
| `json.JSONDecodeError` | JSON ka syntax galat hai (comma, quotes, etc.) |
| `KeyError` | Dictionary mein key nahi hai |
| `IndexError` | List mein itna index nahi hai |
| `TypeError` | Python object JSON mein convert nahi ho sakta (e.g. `set`, `datetime`) |

```python
import json

try:
    with open("data.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print(data["name"])

except FileNotFoundError:
    print("File nahi mili")
except json.JSONDecodeError as e:
    print("JSON galat hai:", e)
except KeyError as e:
    print("Key nahi mili:", e)
```

> Note: `json.JSONDecodeError`, `ValueError` ka subclass hai.

### Custom Objects (jaise datetime) ko Save Karna

```python
import json
from datetime import datetime

data = {"time": datetime.now()}

print(json.dumps(data, default=str))   # datetime ko string bana deta hai
```

---

## 16. Common Mistakes

| Galat | Sahi | Wajah |
|-------|------|-------|
| `{'name': 'Ali'}` | `{"name": "Ali"}` | JSON mein single quotes allowed nahi |
| `{"a": 1,}` | `{"a": 1}` | Trailing comma allowed nahi |
| `{"ok": True}` | `{"ok": true}` | JSON mein `true` lowercase |
| `{"x": None}` | `{"x": null}` | JSON mein `null` hota hai |
| `{"a": 1} // comment` | Comment hatao | JSON mein comments nahi hote |
| `json.load(text)` | `json.loads(text)` | String ke liye `loads` |
| `json.loads(file)` | `json.load(file)` | File ke liye `load` |
| `open(..., "w")` phir read karna | Pehle read, phir write | `"w"` mode file khali kar deta hai |
| `data["key"]` jab key na ho | `data.get("key")` | KeyError se bachne ke liye |

> Python ka `print(data)` single quotes dikhata hai (`{'name': 'Ali'}`). Ye **Python dict** hai, JSON nahi.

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

| Yaad Rakho | |
|------------|--|
| JSON | Text format jo data store / exchange karta hai |
| Keys | Hamesha double quotes mein |
| `load` / `dump` | File ke saath |
| `loads` / `dumps` | String ke saath |
| Update karna | Read → Modify → Write |
| Safe access | `.get()` aur `try / except` |
