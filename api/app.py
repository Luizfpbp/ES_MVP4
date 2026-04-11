from flask import Flask
from config.db import db
from flask_cors import CORS
from controllers.prediction_controller import prediction_bp

app = Flask(__name__)

CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///predictions.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# registrar rotas
app.register_blueprint(prediction_bp)

if __name__ == "__main__":
    app.run(debug=True)