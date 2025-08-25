import re
from typing import Callable, Dict, List, Optional, Pattern, Tuple

from .response import Response
from .exceptions import HTTPError


RouteEntry = Tuple[Pattern[str], Callable[..., Response]]


def _compile_path(path: str) -> Pattern[str]:
	"""Convert a path like '/users/{id}' to a regex with named groups."""
	pattern = re.sub(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", r"(?P<\1>[^/]+)", path)
	return re.compile(f"^{pattern}$")


class Router:
	def __init__(self) -> None:
		self._routes: Dict[str, List[RouteEntry]] = {}

	def add_route(self, path: str, handler: Callable[..., Response], methods: Optional[List[str]] = None) -> None:
		methods = [m.upper() for m in (methods or ["GET"])]
		compiled = _compile_path(path)
		for method in methods:
			self._routes.setdefault(method, []).append((compiled, handler))

	def match(self, method: str, path: str) -> Tuple[Callable[..., Response], Dict[str, str]]:
		"""Return the handler and extracted path params for the route."""
		method = method.upper()
		candidates = self._routes.get(method)
		if not candidates:
			raise HTTPError(405, "Method Not Allowed")

		for regex, handler in candidates:
			match = regex.match(path)
			if match:
				return handler, match.groupdict()

		raise HTTPError(404, "Not Found")
