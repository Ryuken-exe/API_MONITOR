# Requests Library Notes (Hinglish)

`requests` Python ki popular library hai jo HTTP requests bhejne ke liye use hoti hai (API calls, web scraping, etc.).

---

## Table of Contents

1. [Install aur Import](#1-install-aur-import)
2. [requests.get()](#2-requestsget)
3. [Timeout](#3-timeout)
4. [Status Code](#4-status-code)
5. [Response Object ke Important Attributes](#5-response-object-ke-important-attributes)
6. [Params aur Headers](#6-params-aur-headers)
7. [Other HTTP Methods](#7-other-http-methods)
8. [Exception Handling](#8-exception-handling)
9. [Complete Example](#9-complete-example)

---

## 1. Install aur Import

```bash
pip install requests
```

```python
import requests
```

---

## 2. requests.get()

- `requests.get()` **actual HTTP request bhejta hai** server ko.
- Server ka reply ek `Response` object ke form mein milta hai.

```python
response = requests.get(url, timeout=10)
```

| Part | Matlab |
|------|--------|
| `url` | Jis address par request bhejni hai |
| `timeout=10` | Maximum 10 seconds wait karega, uske baad error dega |
| `response` | Server ke reply wala object |

---

## 3. Timeout

- Bina `timeout` ke request **hamesha ke liye atak sakti hai** agar server reply na de.
- Isliye hamesha `timeout` lagana best practice hai.

```python
response = requests.get(url, timeout=10)          # 10 sec total
response = requests.get(url, timeout=(3, 10))     # (connect timeout, read timeout)
```

---

## 4. Status Code

- `response.status_code` batata hai ki **server ne kya response diya**.

```python
print(f"Status Code: {response.status_code}")
```

### Common Status Codes

| Code | Meaning | Matlab |
|------|---------|--------|
| `200` | OK | Request successful |
| `201` | Created | Naya resource ban gaya (POST ke baad) |
| `204` | No Content | Success, par koi data nahi |
| `301` | Moved Permanently | URL permanently change ho gaya |
| `400` | Bad Request | Request galat hai |
| `401` | Unauthorized | Login / API key chahiye |
| `403` | Forbidden | Access allowed nahi |
| `404` | Not Found | Page / resource nahi mila |
| `429` | Too Many Requests | Rate limit cross ho gayi |
| `500` | Internal Server Error | Server mein problem |
| `503` | Service Unavailable | Server abhi available nahi |

**Range yaad rakhne ka tarika:**

| Range | Type |
|-------|------|
| `2xx` | Success |
| `3xx` | Redirect |
| `4xx` | Client error (aapki galti) |
| `5xx` | Server error (server ki galti) |

---

## 5. Response Object ke Important Attributes

| Attribute / Method | Kaam |
|--------------------|------|
| `response.status_code` | HTTP status code (int) |
| `response.text` | Response body string form mein |
| `response.json()` | JSON response ko dict/list mein convert karta hai |
| `response.content` | Response body bytes form mein (images, files ke liye) |
| `response.headers` | Response headers (dict jaisa) |
| `response.url` | Final URL (redirect ke baad ka) |
| `response.ok` | `True` agar status code 400 se kam hai |
| `response.elapsed` | Request mein kitna time laga |
| `response.raise_for_status()` | 4xx / 5xx par `HTTPError` raise karta hai |

```python
response = requests.get("https://api.github.com", timeout=10)

print(response.status_code)
print(response.headers["Content-Type"])
print(response.json())
```

---

## 6. Params aur Headers

### Params (URL query string)

```python
params = {"q": "python", "page": 1}
response = requests.get("https://example.com/search", params=params, timeout=10)
print(response.url)   # https://example.com/search?q=python&page=1
```

### Headers

```python
headers = {"User-Agent": "MyApp/1.0", "Authorization": "Bearer TOKEN"}
response = requests.get(url, headers=headers, timeout=10)
```

---

## 7. Other HTTP Methods

| Method | Use |
|--------|-----|
| `requests.get()` | Data lena |
| `requests.post()` | Data bhejna / naya banana |
| `requests.put()` | Poora data update karna |
| `requests.patch()` | Thoda data update karna |
| `requests.delete()` | Data delete karna |

```python
response = requests.post(url, json={"name": "Ali"}, timeout=10)
```

---

## 8. Exception Handling

| Exception | Kab aata hai |
|-----------|--------------|
| `requests.exceptions.RequestException` | Base class, sab errors pakadta hai |
| `requests.exceptions.Timeout` | Timeout ho gaya |
| `requests.exceptions.ConnectionError` | Internet / server connection fail |
| `requests.exceptions.HTTPError` | `raise_for_status()` se 4xx / 5xx par |
| `requests.exceptions.InvalidURL` | URL galat hai |

```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Request timeout ho gayi")
except requests.exceptions.ConnectionError:
    print("Connection fail ho gaya")
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
except requests.exceptions.RequestException as e:
    print("Kuch aur error:", e)
```

> Tip: Specific exceptions pehle likho, `RequestException` sabse last mein.

---

## 9. Complete Example

```python
import requests

url = "https://api.github.com"

try:
    response = requests.get(url, timeout=10)
    print(f"Status Code: {response.status_code}")

    if response.status_code == 200:
        data = response.json()
        print(data)
    else:
        print("Kuch gadbad hai")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```
