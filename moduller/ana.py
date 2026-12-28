from flask import Blueprint, render_template

ana_bp = Blueprint("ana", __name__)

@ana_bp.route("/")
def index():
    return render_template("index.html")
