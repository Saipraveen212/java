from typing import Callable, List, Optional, Tuple

from .request import Request
from .response import Response
from .router import Router
from .exceptions import HTTPError


Middleware = Callable[[Request, Callable[[Request], Response]], Response]


class App:
	def __init__(self) -> None:
		self.router = Router()
		self._middleware: List[Middleware] = []

	def route(self, path: str, methods: Optional[List[str]] = None):
		"""Decorator to register a handler for a given path and optional HTTP methods."""

		def decorator(handler: Callable[..., Response]):
			self.router.add_route(path, handler, methods)
			return handler

		return decorator

	def use(self, middleware: Middleware) -> None:
		"""Register a middleware. Signature: (request, next) -> Response"""
		self._middleware.append(middleware)

	def __call__(self, environ, start_response):
		request = Request.from_environ(environ)
		try:
			handler, params = self.router.match(request.method, request.path)
			request.path_params.update(params)

			def endpoint(_: Request) -> Response:
				return handler(request, **params)

			response = self._apply_middleware(request, endpoint)
		except HTTPError as e:
			response = Response.text(e.message, status=e.status)
		except Exception:
			response = Response.text("Internal Server Error", status=500)

		start_response(response.status_line, response.headers)
		return [response.body]

	def _apply_middleware(self, request: Request, endpoint: Callable[[Request], Response]) -> Response:
		"""Apply middleware stack around the endpoint."""
		next_callable = endpoint

		# Bind loop variables using a helper to avoid late binding in closures
		def wrap(next_fn: Callable[[Request], Response], mw: Middleware) -> Callable[[Request], Response]:
			return lambda req: mw(req, next_fn)

		for mw in reversed(self._middleware):
			next_callable = wrap(next_callable, mw)

		return next_callable(request)
