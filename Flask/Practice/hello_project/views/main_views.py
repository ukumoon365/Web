from flask import Blueprint

bp = Blueprint("main", __name__, url_prefix="/")


@bp.route("/")
def hello_world():
    return "Hello world"


@bp.route("/home")
def hello_home():
    return "Home"
