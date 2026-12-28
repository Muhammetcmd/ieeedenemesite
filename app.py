from flask import Flask
from moduller.ana import ana_bp
from moduller.etkinlikler import etkinlikler_bp
from moduller.ekip import ekip_bp
from moduller.iletisim import iletisim_bp

app = Flask(__name__)
app.register_blueprint(ana_bp)
app.register_blueprint(etkinlikler_bp)
app.register_blueprint(ekip_bp)
app.register_blueprint(iletisim_bp)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
