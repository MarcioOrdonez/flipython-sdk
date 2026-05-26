# flipython-sdk

Python SDK for reading feature flag state from a Flipython API.

`flipython-sdk` keeps the client surface intentionally small: create a client,
ask whether a feature flag is enabled, and let `httpx` handle request transport
and HTTP status errors.

## Requirements

- Python 3.9 or newer
- A reachable Flipython API endpoint
- An API key for that endpoint, if the API requires authentication

## Installation

Install the package from this repository while developing:

```bash
pip install -e .
```

Or install dependencies with `uv`:

```bash
uv sync
```

## Quick Start

```python
from flipython_sdk import Client

client = Client(
    base_url="https://api.example.com",
    api_key="your-api-key",  # optional
)

if client.is_enabled("new-homepage"):
    print("Feature is enabled")
else:
    print("Feature is disabled")
```

## Client

```python
from flipython_sdk import Client

client = Client(base_url="https://api.example.com", api_key="your-api-key")
```

### Arguments

- `base_url`: Base URL for the Flipython API.
- `api_key`: Optional API key. When provided, it is sent as a bearer token in
  the `Authorization` header.

The client uses a reusable `httpx.Client` instance with a 2 second timeout.

## Checking a Feature Flag

```python
enabled = client.is_enabled("flag-key")
```

`is_enabled()` sends a `POST` request to:

```text
/feature-flags/by-key
```

With the JSON payload:

```json
{
  "key": "flag-key"
}
```

The API response must include an `enabled` field:

```json
{
  "enabled": true
}
```

The method returns that value as a Python `bool`.

## Error Handling

HTTP errors are raised by `httpx` through `response.raise_for_status()`.

For example, a `404`, `401`, or `500` response raises an
`httpx.HTTPStatusError`. Network and timeout failures are also raised by
`httpx`.

```python
import httpx
from flipython_sdk import Client

client = Client(base_url="https://api.example.com", api_key="your-api-key")

try:
    enabled = client.is_enabled("checkout-redesign")
except httpx.HTTPError as exc:
    print(f"Could not read feature flag: {exc}")
```

## Development

Run the test suite from the project root:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Project layout:

```text
src/flipython_sdk/
  __init__.py
  client.py
  exceptions.py
  models.py
tests/
  test_client.py
```

## Current Scope

This package currently exposes:

- `Client`
- `Client.is_enabled(flag_key)`

Future versions can add typed response models, async support, custom exception
classes, and additional Flipython API methods as the API surface grows.
