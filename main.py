from flask import Flask, render_template, request
from joblib import load
import numpy as np

app = Flask(__name__)

# Загрузка модели и меток
model = load("models/final_model.joblib")
labels = load("models/labels.joblib")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = []
    probs = []
    text = ""

    if request.method == "POST":
        text = request.form["user_input"]

        # Получаем вероятности напрямую через pipeline
        pred_probs = model.predict_proba([text])

        # Проверяем тип (важно для MultiOutputClassifier)
        if isinstance(pred_probs, list):
            probs = [float(p[0][1] if isinstance(p[0], (list, np.ndarray)) else p[1]) for p in pred_probs]
        else:
            probs = pred_probs[0].tolist()

        # Тематики с вероятностью >= 0.5
        prediction = [labels[i] for i, p in enumerate(probs) if p >= 0.5]
        if not prediction:
            prediction = ["❌ Ничего не найдено"]

    return render_template("index.html",
                           prediction=prediction,
                           user_input=text,
                           probs=list(probs),
                           labels=list(labels))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
