import joblib
import pandas as pd
from sklearn.metrics import accuracy_score

def test_model_performance():
    model = joblib.load('MachineLearning/models/heart_model.pkl')

    X_test = pd.read_csv('MachineLearning/data/X_test.csv')
    y_test = pd.read_csv('MachineLearning/data/y_test.csv')

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)

    assert acc > 0.7