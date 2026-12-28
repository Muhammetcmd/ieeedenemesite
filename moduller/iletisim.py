from flask import Blueprint, render_template

iletisim_bp = Blueprint("iletisim", __name__)

@iletisim_bp.route("/iletisim/")
def index():
    return render_template("iletisim.html")
