import os
import joblib
import pandas as pd

from flask import Flask, jsonify, request, render_template
from database import get_db_connection

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")

# Load trained models
loaded_model = joblib.load(
    os.path.join(MODEL_DIR, "student_performance_model.pkl")
)

loaded_early_model = joblib.load(
    os.path.join(MODEL_DIR, "early_prediction_model.pkl")
)

# Load prediction test datasets
X_test = joblib.load(
    os.path.join(MODEL_DIR, "X_test.pkl")
)

X_early_test = joblib.load(
    os.path.join(MODEL_DIR, "X_early_test.pkl")
)


def get_prediction(student_index, model_type):

    if model_type == "original":
        if student_index >= len(X_test):
            return {"error": "Invalid student index"}
        student_data = X_test.iloc[[student_index]]
        model = loaded_model

    elif model_type == "early":
        if student_index >= len(X_early_test):
            return {"error": "Invalid student index"}
        student_data = X_early_test.iloc[[student_index]]
        model = loaded_early_model

    else:
        return {"error": "Invalid model type"}

    predicted_grade = float(model.predict(student_data)[0])

    if predicted_grade <= 7:
        risk_level = "High Support"
        recommendation = "Provide additional academic support and practice."
    elif predicted_grade <= 10:
        risk_level = "Moderate Support"
        recommendation = "Provide targeted revision and regular assessments."
    else:
        risk_level = "Regular Monitoring"
        recommendation = "Continue regular learning and performance monitoring."

    return {
        "predicted_grade": round(predicted_grade, 2),
        "risk_level": risk_level,
        "recommendation": recommendation,
        "model_type": model_type
    }


@app.route("/api/students")
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM students")
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        conn.close()


@app.route("/api/learning-gaps")
def get_learning_gaps():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM learning_gaps")
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        conn.close()


@app.route("/api/interventions")
def get_interventions():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM interventions")
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        conn.close()


@app.route("/api/student-report/<student_id>")
def get_student_report(student_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT
                a.topic,
                a.marks_obtained,
                a.maximum_marks,
                a.percentage,
                lg.learning_status,
                i.recommendation,
                i.status
            FROM assessments a
            JOIN learning_gaps lg
                ON a.student_id = lg.student_id
                AND a.topic = lg.topic
            JOIN interventions i
                ON a.student_id = i.student_id
                AND a.topic = i.topic
            WHERE a.student_id = %s
        """, (student_id,))
        return jsonify(cursor.fetchall())
    finally:
        cursor.close()
        conn.close()


@app.route("/api/update-intervention", methods=["POST"])
def update_intervention_status():

    data = request.get_json(silent=True) or {}

    student_id = data.get("student_id")
    topic = data.get("topic")
    status = data.get("status")

    if not student_id or not topic:
        return jsonify({"error": "Student ID and topic are required"}), 400

    if status not in ["Pending", "In Progress", "Completed"]:
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE interventions
            SET status = %s
            WHERE student_id = %s AND topic = %s
        """, (status, student_id, topic))

        if cursor.rowcount == 0:
            cursor.execute("""
                SELECT intervention_id
                FROM interventions
                WHERE student_id = %s AND topic = %s
            """, (student_id, topic))

            if cursor.fetchone() is None:
                conn.rollback()
                return jsonify({"error": "Intervention not found"}), 404

        conn.commit()

        return jsonify({
            "message": "Intervention status updated successfully",
            "status": status
        })
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


@app.route("/api/predict/<int:student_index>")
def predict_student_api(student_index):

    result = get_prediction(student_index, "original")

    if "error" in result:
        return jsonify(result), 400

    result["student_index"] = student_index
    return jsonify(result)


@app.route("/api/predict-model/<model_type>/<int:student_index>")
def predict_selected_model(model_type, student_index):

    result = get_prediction(student_index, model_type)

    if "error" in result:
        return jsonify(result), 400

    result["student_index"] = student_index
    return jsonify(result)


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)