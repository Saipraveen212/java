import io
from typing import Dict, Iterable, List, Tuple

from wsgiref.util import setup_testing_defaults


def call_app(app, method: str, path: str, body: bytes | None = None, headers: Iterable[Tuple[str, str]] | None = None):
	"""Call a WSGI app and return (status_code, headers_list, body_bytes)."""
	environ: Dict[str, object] = {}
	setup_testing_defaults(environ)
	environ["REQUEST_METHOD"] = method
	environ["PATH_INFO"] = path
	env_headers = {k: v for k, v in (headers or [])}
	for k, v in env_headers.items():
		key = "HTTP_" + k.upper().replace("-", "_")
		environ[key] = v
	body_bytes = body or b""
	environ["wsgi.input"] = io.BytesIO(body_bytes)
	environ["CONTENT_LENGTH"] = str(len(body_bytes)) if body_bytes else "0"

	status_line_ref: List[str] = []
	response_headers: List[Tuple[str, str]] = []

	def start_response(status_line: str, headers_list: List[Tuple[str, str]]):
		status_line_ref.append(status_line)
		response_headers.extend(headers_list)

	body_iterable = app(environ, start_response)
	data = b"".join(body_iterable)
	status_code = int(status_line_ref[0].split(" ")[0]) if status_line_ref else 0
	return status_code, response_headers, data
