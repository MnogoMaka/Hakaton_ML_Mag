from joblib import load

# Загружаем pipeline-модель и метки
model = load("../models/final_model.joblib")
labels = load("../models/labels.joblib")

# Примеры текстов
texts = [
    "Роналду забил гол в финале чемпионата мира",
    "Как пережить развод и найти счастье заново",
    "Купи кроссовки со скидкой! Только сегодня!",
    "Сегодня Путин выступил с заявлением в Госдуме",
    "🤣 Сегодня день приколов и мемов!"
]

# Предсказания
preds = model.predict(texts)

# Красивый вывод
for text, label in zip(texts, preds):
    predicted_topics = [labels[i] for i, val in enumerate(label) if val]
    print("📝 Текст:", text)
    print("🏷️ Темы:", predicted_topics if predicted_topics else "❌ Ничего не найдено")
    print("---")
