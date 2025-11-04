from flask import Flask, Blueprint
from database import db
from routers.api import api_bp
from models.application import Application
from models.company import Company

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(api_bp, url_prefix="/api")

with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)