# MiniWeb

A tiny, readable WSGI web framework with routing, middleware, JSON helpers, templates, and static files.

## Quickstart

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the example app:

```bash
python examples/app.py
```

3. Visit `http://127.0.0.1:8000`.

## Features

- Routing with path params: `/users/{id}`
- Middleware pipeline: `app.use(middleware)`
- Helpers: `Request.json()`, `Response.json()`, `Response.text()`, `Response.html()`
- Jinja2 templating via `Templates(directory)`
- Static files via `StaticFiles(directory, url_prefix)`

## Example

```python
from miniweb import App, Response

app = App()

@app.route("/")
def home(req):
    return Response.text("Hello")
```

## Testing

Run tests with:

```bash
pytest -q
```

The `tests/` folder includes routing, JSON, and static file tests.
