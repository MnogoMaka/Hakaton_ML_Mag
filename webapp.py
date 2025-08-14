from flask import Flask, render_template, request
from joblib import load
import numpy as np

app = Flask(__name__)

# Конфигурация Google Drive
MODEL_URL = 'https://drive.google.com/uc?id=1f9Shb1_N2iG977ytPS1cohOoHLI0T5rS'
LABELS_URL = 'https://drive.google.com/uc?id=1OSPJ4AztEUEs5lhx9FNrNqWaPytGsuY0'
MODEL_PATH = 'downloaded_model.joblib'
LABELS_PATH = 'downloaded_labels.joblib'

def download_files():
    """Загрузка файлов с Google Drive при их отсутствии"""
    if not os.path.exists(MODEL_PATH):
        print("Загрузка модели...")
        gdown.download(MODEL_URL, MODEL_PATH, quiet=False)
    
    if not os.path.exists(LABELS_PATH):
        print("Загрузка меток...")
        gdown.download(LABELS_URL, LABELS_PATH, quiet=False)

# Загрузка файлов при старте приложения
download_files()

# Загрузка модели и меток
model = load("models/final_model.joblib")
labels = load("models/labels.joblib")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = []
    probs = []
    text = ""

    if request.method == "POST":
        text = request.form["text"]

        # Получаем вероятности напрямую через pipeline
        pred_probs = model.predict_proba([text])

        if isinstance(pred_probs, list):
            probs = [float(p[0][1] if isinstance(p[0], (list, np.ndarray)) else p[1]) for p in pred_probs]
        else:
            probs = pred_probs[0].tolist()

        # Отбираем метки с вероятностью >= 0.5
        prediction = [labels[i] for i, p in enumerate(probs) if p >= 0.5]
        if not prediction:
            prediction = ["❌ Ничего не найдено"]

    return render_template("index.html",
                           prediction=prediction,
                           text=text,
                           probs=list(probs),
                           labels=list(labels))

if __name__ == "__main__":
    app.run(debug=True)
