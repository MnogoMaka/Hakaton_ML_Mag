import pandas as pd
from joblib import load
import os

# 📁 Базовая директория проекта (относительно этого файла)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 🔹 Загружаем CSV с очисткой меток
def load_dataset(path=os.path.join(BASE_DIR, "../parsing/merged_dataset.csv")):
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Файл с датасетом не найден: {path}")
    
    df = pd.read_csv(path)

    # Очистка и нормализация меток
    def clean_label(label):
        if isinstance(label, str):
            return [l.strip().lower() for l in label.split(",") if l.strip()]
        return []

    df["label"] = df["label"].apply(clean_label)
    return df

# 🔹 Загружаем метки
def load_labels(path=os.path.join(BASE_DIR, "../models/labels.joblib")):
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Не найден labels.joblib: {path}")
    return load(path)

# 🔹 Загружаем обученную модель
def load_model(path=os.path.join(BASE_DIR, "../models/final_model.joblib")):
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Не найден final_model.joblib: {path}")
    return load(path)
