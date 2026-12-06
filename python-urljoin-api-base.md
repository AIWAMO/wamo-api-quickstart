# Why Python’s urljoin Drops /v1 From an API URL

A Python script asks for a model list, but it receives a 404 or an HTML page instead of JSON. Before rotating the API key or adding retries, print the HTTP method and the URL path (not the headers). If the path is `/models` instead of `/v1/models`, the client may be sending a valid URL to the wrong route.

## What the two slashes mean

[Python’s `urljoin`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urljoin) resolves references the way a browser resolves links. It doesn’t simply append strings. Without the trailing slash, `/v1` is the last path segment and a relative reference replaces it. A reference beginning with a slash starts at the host root even when the base ends with a slash. And if both the base and the reference include `v1`, the result can include it twice.

| Base path | Reference | Result path |
| --- | --- | --- |
| `/v1` | `models` | `/models` |
| `/v1/` | `/models` | `/models` |
| `/v1/` | `models` | `/v1/models` |
| `/v1/` | `v1/models` | `/v1/v1/models` |

## Catch the mistake before sending anything

This example needs only the standard library. The last two URL assertions use fixed endpoints from the [WAMO API docs](https://aiwmh.com/docs). For a client written for one known service, keeping the methods and full URLs together makes it clear which operation goes where.

```python
from urllib.parse import urljoin

base = "https://api.example.com/v1"
assert urljoin(base, "models") == "https://api.example.com/models"
assert urljoin(base + "/", "/models") == "https://api.example.com/models"
assert urljoin(base + "/", "models") == "https://api.example.com/v1/models"

# Use a fixed path for each operation when integrating one known service.
endpoints = {
    "list_models": ("GET", "https://aiwmh.com/v1/models"),
    "create_chat": ("POST", "https://aiwmh.com/v1/chat/completions"),
}
assert endpoints["list_models"][1] == urljoin("https://aiwmh.com/v1/", "models")
assert endpoints["create_chat"][1] == urljoin(
    "https://aiwmh.com/v1/", "chat/completions"
)
# Detect accidentally adding a second version segment.
assert urljoin(base + "/", "v1/models") == "https://api.example.com/v1/v1/models"

print("Checked six URL cases without making a request.")
```

Run it with `python3` (without `-O`). All six assertions passed on Python 3.12.16. There are no network requests and no API key is required. This is a URL test, not a test of a gateway, account, or model.

In an SDK, check what its `base_url` option actually expects rather than applying raw `urljoin` rules to the SDK. If the path already matches the docs, the next useful clues are the method, status code, and response content type. For a real first call, try model discovery before sending a generation request; getting a model ID back does not prove chat access or that generation is free.

*Published by the WAMO quickstart project. The URL behavior applies to Python HTTP integrations regardless of provider.*
