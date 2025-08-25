import json

from miniweb import App, Response
from miniweb.static import StaticFiles
from miniweb.testing import call_app


def make_app():
	app = App()

	@app.route("/")
	def home(req):
		return Response.text("ok")

	@app.route("/users/{uid}")
	def user(req, uid: str):
		return Response.json({"uid": uid})

	@app.route("/echo", methods=["POST"])
	def echo(req):
		return Response.json({"echo": req.json()})

	return app


def test_home():
	app = make_app()
	status, headers, body = call_app(app, "GET", "/")
	assert status == 200
	assert body == b"ok"


def test_path_params():
	app = make_app()
	status, headers, body = call_app(app, "GET", "/users/42")
	assert status == 200
	assert json.loads(body.decode()) == {"uid": "42"}


def test_method_not_allowed():
	app = make_app()
	status, headers, body = call_app(app, "POST", "/")
	assert status == 405


def test_not_found():
	app = make_app()
	status, headers, body = call_app(app, "GET", "/missing")
	assert status == 404


def test_json_post():
	app = make_app()
	body = json.dumps({"a": 1}).encode()
	status, headers, body = call_app(app, "POST", "/echo", body=body, headers=[("Content-Type", "application/json")])
	assert status == 200
	assert json.loads(body.decode()) == {"echo": {"a": 1}}


def test_static_files(tmp_path):
	# Create a small static file and mount it
	d = tmp_path
	(d / "hello.txt").write_text("hi")
	app = App()
	app.use(StaticFiles(directory=str(d), url_prefix="/static"))
	status, headers, body = call_app(app, "GET", "/static/hello.txt")
	assert status == 200
	assert body == b"hi"
