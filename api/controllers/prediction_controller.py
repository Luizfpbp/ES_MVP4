from flask import Blueprint, request, jsonify
from service.prediction_service import (
    create_prediction,
    get_all_predictions,
    delete_prediction_by_id
)

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json.get("data")

        if not data:
            return jsonify({"error": "Campo 'data' é obrigatório"}), 400

        required_fields = [
            "Age", "Sex", "RestBP", "Chol", "Fbs", "RestECG",
            "MaxHR", "ExAng", "Oldpeak", "Slope", "Ca",
            "ChestPain_nonanginal", "ChestPain_nontypical", "ChestPain_typical",
            "Thal_normal", "Thal_reversable"
        ]

        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Campo '{field}' é obrigatório"}), 400

        prediction = create_prediction(data)

        return jsonify(prediction.to_dict())

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    

@prediction_bp.route("/predicts", methods=["GET"])
def get_predicts():
    predictions = get_all_predictions()
    return jsonify([p.to_dict() for p in predictions])


@prediction_bp.route("/predicts/<int:id>", methods=["DELETE"])
def delete_predict(id):
    result = delete_prediction_by_id(id)

    if not result:
        return jsonify({"error": "Not found"}), 404

    return jsonify({"message": "Deleted"})