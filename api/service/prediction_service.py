import json
import joblib
import numpy as np

from model.prediction import Prediction

from config.db import db
from ml.model_loader import model

columns = joblib.load("MachineLearning/models/columns.pkl")

def create_prediction(data):
    ordered_data = [data[col] for col in columns]

    data_array = np.array(ordered_data).reshape(1, -1)

    prediction = int(model.predict(data_array)[0])

    new_prediction = Prediction(
        input_data=json.dumps(data),
        prediction=prediction
    )

    db.session.add(new_prediction)
    db.session.commit()

    return new_prediction


def get_all_predictions():
    return Prediction.query.all()


def delete_prediction_by_id(id):
    prediction = Prediction.query.get(id)

    if not prediction:
        return None

    db.session.delete(prediction)
    db.session.commit()

    return True