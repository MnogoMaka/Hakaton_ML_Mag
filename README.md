# Тематическая классификация коротких текстов

##  Цель проекта

Разработка системы для многоклассовой тематической классификации коротких текстов (от 2 до 30 слов).  
Особенности:
- Один текст может относиться к нескольким категориям;
- Текст может не относиться ни к одной из заданных тем.

##  Тематики

- спорт  
- юмор  
- реклама  
- соцсети  
- политика  
- личная жизнь

##  Структура проекта
```text
text_classification_project/
├── main.py                  # Точка входа — Flask-приложение
├── train.py                 # Обучение модели
├── predict.py               # Скрипт для локального тестирования
├── data_loader.py           # Загрузка модели и меток
├── model.py                 # Конфигурация pipeline (TF-IDF, BERT, классификаторы)
├── models/
│   ├── final_model.joblib   # Обученная модель
│   └── labels.joblib        # Список меток
├── data/
│   └── clean_dataset.csv    # Обработанный датасет
├── templates/
│   └── index.html           # HTML для веб-интерфейса
├── Dockerfile               # Docker-инструкция
├── requirements.txt         # Зависимости проекта
└── README.md                # Описание проекта
```

##  Установка зависимостей

```bash
pip install -r requirements.txt
```

##  Запуск веб-приложения

```bash
python main.py
```

Открой: [http://127.0.0.1:8000](http://127.0.0.1:8000)

##  Обучение модели

```bash
python train.py
```

Модель сохраняется в `models/final_model.joblib`, метки — в `models/labels.joblib`.

##  Анализ данных (EDA)

```bash
jupyter notebook eda.ipynb
```

## 🐳 Контейнеризация (Docker)

Сборка и запуск образа:

```bash
docker build -t text-classifier .
docker run -p 8000:8000 text-classifier
```

##  Автор
Мясников Дмитрий Сергеевич

