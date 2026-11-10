# Requests Library Notes

`requests` is a popular Python library for sending HTTP requests (API calls, web scraping, etc.).

---

## Table of Contents

1. [Install and Import](#1-install-and-import)
2. [requests.get()](#2-requestsget)
3. [Timeout](#3-timeout)
4. [Status Code](#4-status-code)
5. [Important Response Attributes](#5-important-response-attributes)
6. [Params and Headers](#6-params-and-headers)
7. [Other HTTP Methods](#7-other-http-methods)
8. [Exception Handling](#8-exception-handling)
9. [Complete Example](#9-complete-example)

---

## 1. Install and Import

```bash
pip install requests
```

```python
import requests
```

---

## 2. requests.get()

- `requests.get()` **sends an actual HTTP request** to the server.
- The server's reply comes back as a `Response` object.

```python
response = requests.get(url, timeout=10)
```

| Part | Meaning |
|------|---------|
| `url` | The address to send the request to |
| `timeout=10` | Waits at most 10 seconds, then raises an error |
| `response` | The object holding the server's reply |

---

## 3. Timeout

- Without a `timeout`, a request can **hang forever** if the server never replies.
- Always setting a `timeout` is best practice.

```python
response = requests.get(url, timeout=10)          # 10 sec total
response = requests.get(url, timeout=(3, 10))     # (connect timeout, read timeout)
```

---

## 4. Status Code

- `response.status_code` tells you **what the server responded with**.

```python
print(f"Status Code: {response.status_code}")
```

### Common Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| `200` | OK | Request successful |
| `201` | Created | New resource created (after POST) |
| `204` | No Content | Success, but no data returned |
| `301` | Moved Permanently | URL has changed permanently |
| `400` | Bad Request | The request is invalid |
| `401` | Unauthorized | Login / API key required |
| `403` | Forbidden | Access not allowed |
| `404` | Not Found | Page / resource not found |
| `429` | Too Many Requests | Rate limit exceeded |
| `500` | Internal Server Error | Problem on the server |
| `503` | Service Unavailable | Server currently unavailable |

**Easy way to remember the ranges:**

| Range | Type |
|-------|------|
| `2xx` | Success |
| `3xx` | Redirect |
| `4xx` | Client error (your mistake) |
| `5xx` | Server error (server's mistake) |

---

## 5. Important Response Attributes

| Attribute / Method | Purpose |
|--------------------|---------|
| `response.status_code` | HTTP status code (int) |
| `response.text` | Response body as a string |
| `response.json()` | Converts a JSON response into a dict/list |
| `response.content` | Response body as bytes (for images, files) |
| `response.headers` | Response headers (dict-like) |
| `response.url` | Final URL (after redirects) |
| `response.ok` | `True` if status code is below 400 |
| `response.elapsed` | Time the request took |
| `response.raise_for_status()` | Raises `HTTPError` on 4xx / 5xx |

```python
response = requests.get("https://api.github.com", timeout=10)

print(response.status_code)
print(response.headers["Content-Type"])
print(response.json())
```

---

## 6. Params and Headers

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
| `requests.get()` | Fetch data |
| `requests.post()` | Send data / create new |
| `requests.put()` | Replace data completely |
| `requests.patch()` | Update part of the data |
| `requests.delete()` | Delete data |

```python
response = requests.post(url, json={"name": "Ali"}, timeout=10)
```

---

## 8. Exception Handling

| Exception | When it occurs |
|-----------|----------------|
| `requests.exceptions.RequestException` | Base class, catches all errors |
| `requests.exceptions.Timeout` | Request timed out |
| `requests.exceptions.ConnectionError` | Network / server connection failed |
| `requests.exceptions.HTTPError` | 4xx / 5xx via `raise_for_status()` |
| `requests.exceptions.InvalidURL` | The URL is invalid |

```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection failed")
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
except requests.exceptions.RequestException as e:
    print("Some other error:", e)
```

> Tip: Put specific exceptions first and `RequestException` last.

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
        print("Something went wrong")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```
