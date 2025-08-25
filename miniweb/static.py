import mimetypes
import os
from typing import Callable

from .request import Request
from .response import Response


class StaticFiles:
	def __init__(self, directory: str, url_prefix: str = "/static") -> None:
		self.directory = os.path.abspath(directory)
		self.url_prefix = url_prefix.rstrip("/")

	def __call__(self, request: Request, next: Callable[[Request], Response]) -> Response:
		if request.path.startswith(self.url_prefix + "/") or request.path == self.url_prefix:
			rel_path = request.path[len(self.url_prefix) :]
			rel_path = rel_path.lstrip("/")
			unsafe_path = os.path.join(self.directory, rel_path)
			abs_path = os.path.abspath(unsafe_path)
			if not abs_path.startswith(self.directory):
				return Response.text("Not Found", status=404)
			if not os.path.isfile(abs_path):
				return Response.text("Not Found", status=404)
			with open(abs_path, "rb") as f:
				data = f.read()
			ctype, _ = mimetypes.guess_type(abs_path)
			headers = []
			if ctype:
				headers.append(("Content-Type", ctype))
			return Response(data, status=200, headers=headers)
		return next(request)
