import json
import urllib.parse
from typing import Any, Dict


class Request:
	def __init__(self, method: str, path: str, query: Dict[str, str], headers: Dict[str, str], body: bytes, environ: dict) -> None:
		self.method = method
		self.path = path
		self.query = query
		self.headers = headers
		self.body = body
		self.environ = environ
		self.path_params: Dict[str, str] = {}

	@classmethod
	def from_environ(cls, environ: dict) -> "Request":
		method = (environ.get("REQUEST_METHOD") or "GET").upper()
		path = environ.get("PATH_INFO") or "/"
		query_string = environ.get("QUERY_STRING") or ""
		query = {
			k: (v[0] if isinstance(v, list) else v)
			for k, v in urllib.parse.parse_qs(query_string, keep_blank_values=True).items()
		}

		headers: Dict[str, str] = {}
		for key, value in environ.items():
			if key.startswith("HTTP_"):
				hdr = key[5:].replace("_", "-").title()
				headers[hdr] = value  # type: ignore[assignment]
		if environ.get("CONTENT_TYPE"):
			headers["Content-Type"] = environ["CONTENT_TYPE"]
		if environ.get("CONTENT_LENGTH"):
			headers["Content-Length"] = environ["CONTENT_LENGTH"]

		wsgi_input = environ.get("wsgi.input")
		length = int(environ.get("CONTENT_LENGTH") or 0)
		body = wsgi_input.read(length) if length and wsgi_input else b""

		return cls(method, path, query, headers, body, environ)

	def json(self) -> Any:
		if not self.body:
			return None
		return json.loads(self.body.decode("utf-8"))

	def text(self) -> str:
		return self.body.decode("utf-8")
