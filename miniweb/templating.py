from typing import Any, Dict

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .response import Response


class Templates:
	def __init__(self, directory: str) -> None:
		self.directory = directory
		self.env = Environment(
			loader=FileSystemLoader(directory),
			autoescape=select_autoescape(["html", "xml"]),
		)

	def render(self, template_name: str, context: Dict[str, Any] | None = None) -> Response:
		context = context or {}
		template = self.env.get_template(template_name)
		return Response.html(template.render(**context))
