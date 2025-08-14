import pandas as pd

# Загружаем полный датасет
df = pd.read_csv("data/train.csv")


# Список спортивных категорий (можно дополнить)
sports = [
    "football", "hockey", "basketball", "winter_sport", "extreme",
    "tennis", "boxing", "fighting", "sport", "olympics"
]

# Фильтруем только спортивные новости
df_sport = df[df['category'].isin(sports)]

# Удаляем пропуски и берём первые 2000 строк
df_sport = df_sport.dropna(subset=["text"]).head(2000)

# Добавляем колонку label со значением "Спорт"
df_sport = df_sport[["text"]]
df_sport.insert(1, "label", "Спорт")

# Сохраняем результат
df_sport.to_csv("data/sport.csv", index=False, encoding="utf-8")
print("✅ Файл 'data/sport.csv' успешно создан с", len(df_sport), "строками.")
