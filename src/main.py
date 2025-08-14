from flask import Flask, render_template, request
from joblib import load
import numpy as np
import gdown
import os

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
try:
    model = load(MODEL_PATH)
    labels = load(LABELS_PATH)
    print("Модель и метки успешно загружены!")
    print(f"Доступные классы: {labels}")
except Exception as e:
    print(f"Ошибка загрузки модели: {e}")
    raise

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = []
    probs = []
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("user_input", "").strip()
        
        if not user_input:
            return render_template("index.html", prediction=["❌ Введите текст!"])
        
        try:
            # Получаем вероятности для всех классов
            pred_probs = model.predict_proba([user_input])
            
            # Обработка разных форматов вывода (для разных типов моделей)
            if isinstance(pred_probs, list):
                probs = [float(p[0][1] if isinstance(p[0], (list, np.ndarray)) else p[1]) for p in pred_probs]
            else:
                probs = pred_probs[0].tolist()

            # Выбираем темы с вероятностью >= 50%
            prediction = [labels[i] for i, p in enumerate(probs) if p >= 0.5]
            
            if not prediction:
                prediction = ["❌ Ничего не найдено"]
                
        except Exception as e:
            print(f"Ошибка предсказания: {e}")
            prediction = [f"❌ Ошибка анализа: {str(e)}"]

    return render_template("index.html",
                         prediction=prediction,
                         user_input=user_input,
                         probs=probs if 'probs' in locals() else [],
                         labels=labels.tolist() if hasattr(labels, 'tolist') else labels)

if __name__ == "__main__":
    app.run('localhost', 5000)