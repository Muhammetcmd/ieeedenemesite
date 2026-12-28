from flask import Blueprint, render_template

etkinlikler_bp = Blueprint("etkinlikler", __name__)

liste = [
    ('17 Şubat 2027', 'Tanışma toplantısı: topluluğu ve takımları tanıyoruz'),
    ('10 Mart 2027', 'Web atölyesi: ilk internet sayfanı yap'),
    ('14 Nisan 2027', 'Elektronik ve robotik atölyesi: ilk devreni kur'),
    ('12 Mayıs 2027', 'Proje günü: takımlar fikirlerini sunuyor'),
]

@etkinlikler_bp.route("/etkinlikler/")
def index():
    return render_template("etkinlikler.html", liste=liste)
