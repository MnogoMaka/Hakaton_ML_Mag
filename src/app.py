from flask import Flask, request, jsonify
from transformers import BertTokenizer, BertForSequenceClassification
import torch
import numpy as np
import os

# Инициализация
app = Flask("name")
MODEL_PATH = "bert_model"
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Загрузка модели и токенизатора
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH).to(DEVICE)
model.eval()

# Загрузка классов
label_classes = np.load("label_classes.npy")

# Предсказание
def predict(text):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=256
    ).to(DEVICE)

    with torch.no_grad():
        logits = model(**inputs).logits
        prediction = torch.argmax(logits, dim=-1).item()

    return label_classes[prediction]

# Роут
@app.route("/predict", methods=["POST"])
def predict_route():
    data = request.get_json()
    if "text" not in data:
        return jsonify({"error": "Missing 'text' field"}), 400

    text = data["text"]
    try:
        predicted_class = predict(text)
        return jsonify({"prediction": predicted_class})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Запуск
