from config.db import db
import json

class Prediction(db.Model):
    __tablename__ = "predictions"

    id = db.Column(db.Integer, primary_key=True)
    input_data = db.Column(db.Text)
    prediction = db.Column(db.Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "input": json.loads(self.input_data),
            "prediction": self.prediction
        }