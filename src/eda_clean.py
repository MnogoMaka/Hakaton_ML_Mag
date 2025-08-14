import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MultiLabelBinarizer
import os

# 📂 Пути
input_path = "../parsing/merged_dataset.csv"
output_path = "../parsing/clean_dataset.csv"


# 📥 Загрузка данных
df = pd.read_csv(input_path)

# 🧹 Очистка данных
df.dropna(subset=["text", "label"], inplace=True)
df["label"] = df["label"].apply(lambda x: [x.strip()] if isinstance(x, str) else [])

# 📊 Распределение тем
df["label"].explode().value_counts().plot(kind="bar", title="Распределение тем")
plt.xlabel("Темы")
plt.ylabel("Количество")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 📏 Длина текстов
df["text_length"] = df["text"].apply(lambda x: len(str(x).split()))
df["text_length"].hist(bins=30)
plt.title("Распределение длины текстов (в словах)")
plt.xlabel("Число слов")
plt.ylabel("Частота")
plt.tight_layout()
plt.show()

# 📎 Количество меток в тексте
df["num_labels"] = df["label"].apply(len)
df["num_labels"].value_counts().sort_index().plot(kind="bar", title="Количество тем в тексте")
plt.xlabel("Число тем")
plt.ylabel("Количество текстов")
plt.tight_layout()
plt.show()

# 🔗 Корреляция между темами
mlb = MultiLabelBinarizer()
y = pd.DataFrame(mlb.fit_transform(df["label"]), columns=mlb.classes_)
corr = y.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Корреляция между тематиками")
plt.tight_layout()
plt.show()

# 📌 Пример по каждой теме
for label in y.columns:
    example = df[df["label"].apply(lambda x: label in x)].sample(1)["text"].values[0]
    print(f"\n{label.upper()}:\n{example}")

# 💾 Сохраняем очищенный датасет
df.drop(columns=["text_length", "num_labels"], inplace=True)
df.to_csv(output_path, index=False)
print(f"\n✅ Очищенный датасет сохранён в {output_path}")
