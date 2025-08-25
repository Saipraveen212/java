import json
from typing import Dict, Iterable, List, Tuple


_REASONS: Dict[int, str] = {
	200: "OK",
	201: "Created",
	204: "No Content",
	301: "Moved Permanently",
	302: "Found",
	400: "Bad Request",
	401: "Unauthorized",
	403: "Forbidden",
	404: "Not Found",
	405: "Method Not Allowed",
	415: "Unsupported Media Type",
	422: "Unprocessable Entity",
	500: "Internal Server Error",
}


class Response:
	def __init__(self, body: bytes = b"", status: int = 200, headers: Iterable[Tuple[str, str]] | None = None) -> None:
		self.status = status
		self.body = body
		self.headers: List[Tuple[str, str]] = list(headers or [])
		self._ensure_content_length()

	@property
	def status_line(self) -> str:
		return f"{self.status} {_REASONS.get(self.status, 'OK')}"

	def _ensure_content_length(self) -> None:
		has_length = any(k.lower() == "content-length" for k, _ in self.headers)
		if not has_length:
			self.headers.append(("Content-Length", str(len(self.body))))

	@classmethod
	def text(cls, content: str, status: int = 200, headers: Iterable[Tuple[str, str]] | None = None) -> "Response":
		headers_list = list(headers or [])
		# Preserve explicit header casing/order; append content-type if not present
		if not any(k.lower() == "content-type" for k, _ in headers_list):
			headers_list.append(("Content-Type", "text/plain; charset=utf-8"))
		return cls(content.encode("utf-8"), status=status, headers=headers_list)

	@classmethod
	def html(cls, content: str, status: int = 200, headers: Iterable[Tuple[str, str]] | None = None) -> "Response":
		headers_list = list(headers or [])
		if not any(k.lower() == "content-type" for k, _ in headers_list):
			headers_list.append(("Content-Type", "text/html; charset=utf-8"))
		return cls(content.encode("utf-8"), status=status, headers=headers_list)

	@classmethod
	def json(cls, data, status: int = 200, headers: Iterable[Tuple[str, str]] | None = None) -> "Response":
		payload = json.dumps(data, separators=(",", ":")).encode("utf-8")
		headers_list = list(headers or [])
		if not any(k.lower() == "content-type" for k, _ in headers_list):
			headers_list.append(("Content-Type", "application/json; charset=utf-8"))
		return cls(payload, status=status, headers=headers_list)
