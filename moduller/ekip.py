from flask import Blueprint, render_template

ekip_bp = Blueprint("ekip", __name__)

liste = [
    ('Danışman hoca', 'Prof. Dr. Ramazan SOLMAZ'),
    ('Topluluk başkanı', 'Yazılım Mühendisi Adayı Muhammet ÖVEZ'),
]

@ekip_bp.route("/ekip/")
def index():
    return render_template("ekip.html", liste=liste)
