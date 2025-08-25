from wsgiref.simple_server import make_server

from miniweb import App, Response, Templates, StaticFiles


app = App()
app.use(StaticFiles(directory="/workspace/examples/static", url_prefix="/static"))
templates = Templates(directory="/workspace/examples/templates")


@app.route("/")
def home(request):
	return templates.render("index.html", {"title": "MiniWeb", "greeting": "Hello, MiniWeb!"})


@app.route("/echo", methods=["POST"]) 
def echo(request):
	data = request.json() or {}
	return Response.json({"you_sent": data})


@app.route("/users/{user_id}")
def user_detail(request, user_id: str):
	return Response.json({"user_id": user_id})


def logger_middleware(request, next):
	_ = request  # example; could log method/path
	return next(request)


app.use(logger_middleware)


if __name__ == "__main__":
	with make_server("127.0.0.1", 8000, app) as httpd:
		print("Serving on http://127.0.0.1:8000")
		httpd.serve_forever()
