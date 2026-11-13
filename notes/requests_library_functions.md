# Python Requests Library --- Functions & Methods

## 1. Main Requests Functions

  Function              Purpose
  --------------------- -------------------------------------------
  `requests.get()`      Fetch data from a server
  `requests.post()`     Send data to a server / create a resource
  `requests.put()`      Replace existing data completely
  `requests.patch()`    Update part of existing data
  `requests.delete()`   Delete a resource

## 2. Response Attributes & Methods

  -----------------------------------------------------------------------
  Attribute / Method                  Purpose
  ----------------------------------- -----------------------------------
  `response.status_code`              Check the HTTP status code

  `response.text`                     Get the response body as a string

  `response.json()`                   Convert a JSON response into a
                                      Python dictionary or list

  `response.content`                  Get the response body as bytes

  `response.headers`                  Access response headers

  `response.url`                      Get the final URL

  `response.ok`                       Check whether the status code is
                                      below 400

  `response.elapsed`                  Check how long the request took

  `response.raise_for_status()`       Raise an HTTP error for 4xx or 5xx
                                      responses
  -----------------------------------------------------------------------

## 3. Important Parameters

  Parameter   Purpose
  ----------- ------------------------------------
  `timeout`   Set the maximum waiting time
  `params`    Send URL query parameters
  `headers`   Send request headers
  `json`      Send JSON data in the request body
  `data`      Send form or body data
  `files`     Upload files
  `auth`      Provide authentication details

## 4. Exception Handling

  ----------------------------------------------------------------------------
  Exception                                Purpose
  ---------------------------------------- -----------------------------------
  `requests.exceptions.RequestException`   General base class for request
                                           errors

  `requests.exceptions.Timeout`            The request timed out

  `requests.exceptions.ConnectionError`    The connection failed

  `requests.exceptions.HTTPError`          An HTTP error raised by
                                           `raise_for_status()`

  `requests.exceptions.InvalidURL`         The URL is invalid
  ----------------------------------------------------------------------------

## 5. Most Important to Learn First

1.  `requests.get()`
2.  `requests.post()`
3.  `requests.put()`
4.  `requests.patch()`
5.  `requests.delete()`
6.  `response.json()`
7.  `response.status_code`
8.  `response.raise_for_status()`
9.  `response.headers`
10. `response.text`

**Learning tip:** First understand `GET`, `POST`, and `response.json()`.
They are important foundations for working with APIs.

## 6. Quick Example

``` python
import requests

url = "https://api.github.com"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    print(response.status_code)
    data = response.json()
    print(data)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
```
