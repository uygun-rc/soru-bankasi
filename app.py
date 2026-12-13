import os

from flask import Flask

import db

app = Flask(__name__, instance_relative_config=True)
app.config["DATABASE"] = os.path.join(app.instance_path, "soru_bankasi.db")
os.makedirs(app.instance_path, exist_ok=True)

db.init_app(app)


@app.route("/")
def ana_sayfa():
    return "Soru Bankası kurulumu çalışıyor."


if __name__ == "__main__":
    app.run(debug=True)
