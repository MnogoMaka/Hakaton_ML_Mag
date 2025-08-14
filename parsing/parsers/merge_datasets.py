import os
import pandas as pd

# Пути к исходным CSV
file_paths = [
    "../data/data_ads_post.csv",
    "../data/data_humor.csv",
    "../data/data_pers_life.csv",
    "../data/data_politics.csv",
    "../data/data_social_net.csv",
    "../data/data_sport.csv"
]

# Валидные темы
VALID_LABELS = {"спорт", "юмор", "реклама", "соцсети", "политика", "личная жизнь"}

all_dfs = []

for path in file_paths:
    if not os.path.exists(path):
        print(f"❌ Файл не найден: {path}")
        continue

    df = pd.read_csv(path)

    # 👇 Исправление имен столбцов для двух файлов
    if "category" in df.columns and "label" not in df.columns:
        df.rename(columns={"category": "label"}, inplace=True)

    # Проверка на нужные столбцы
    if "text" in df.columns and "label" in df.columns:
        df = df[["text", "label"]].copy()
        df["label"] = (
            df["label"]
            .astype(str)
            .str.strip()
            .str.lower()
            .replace("рекла", "реклама")
        )
        df = df[df["label"].isin(VALID_LABELS)]
        all_dfs.append(df)
        print(f"✅ Загружено: {path} — {len(df)} строк")
    else:
        print(f"⚠️ Пропущен: {path} — неверные столбцы")

# Объединение
merged_df = pd.concat(all_dfs, ignore_index=True)

# Сохраняем
output_path = "../data/merged_dataset.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
merged_df.to_csv(output_path, index=False, encoding="utf-8")

print("📊 Обнаруженные метки:", merged_df['label'].unique())
print(f"🎯 Готово! merged_dataset.csv содержит {len(merged_df)} строк.")
