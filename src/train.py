import torch
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from transformers import (
    BertTokenizer,
    BertForSequenceClassification,
    Trainer,
    TrainingArguments,
)
from torch.utils.data import Dataset
import os
import signal
import sys

def Train_BERT():
    # Конфигурация
    MODEL_NAME = "DeepPavlov/rubert-base-cased"
    DATA_PATH = "./processed_data.csv"
    MAX_LENGTH = 256
    BATCH_SIZE = 16
    NUM_EPOCHS = 10
    LEARNING_RATE = 2e-5
    OUTPUT_DIR = "bert_model"
    CHECKPOINT_DIR = os.path.join(OUTPUT_DIR, "checkpoints")
    SAVE_STEPS = 50
    SAVE_LIMIT = 5

    # 1. Загрузка и подготовка данных
    df = pd.read_csv(DATA_PATH)
    le = LabelEncoder()
    df["label"] = le.fit_transform(df["category"])
    np.save("label_classes.npy", le.classes_)

    train_texts, val_texts, train_labels, val_labels = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42
    )

    # 2. Определение класса Dataset
    class TextDataset(Dataset):
        def __init__(self, texts, labels, tokenizer, max_length):
            self.texts = texts
            self.labels = labels
            self.tokenizer = tokenizer
            self.max_length = max_length

        def __len__(self):
            return len(self.texts)

        def __getitem__(self, idx):
            text = str(self.texts.iloc[idx])
            label = self.labels.iloc[idx]

            encoding = self.tokenizer(
                text,
                max_length=self.max_length,
                padding="max_length",
                truncation=True,
                return_tensors="pt",
            )

            return {
                "input_ids": encoding["input_ids"].flatten(),
                "attention_mask": encoding["attention_mask"].flatten(),
                "labels": torch.tensor(label, dtype=torch.long),
            }

    # 3. Инициализация модели и токенизатора
    tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)
    model = BertForSequenceClassification.from_pretrained(
        MODEL_NAME, 
        num_labels=len(le.classes_)
    ).to(torch.device("cuda" if torch.cuda.is_available() else "cpu"))

    # 4. Создание датасетов
    train_dataset = TextDataset(train_texts, train_labels, tokenizer, MAX_LENGTH)
    val_dataset = TextDataset(val_texts, val_labels, tokenizer, MAX_LENGTH)

    # 5. Настройка аргументов обучения
    def find_latest_checkpoint():
        if not os.path.exists(CHECKPOINT_DIR):
            return None
        checkpoints = [d for d in os.listdir(CHECKPOINT_DIR) if d.startswith("checkpoint-")]
        return os.path.join(CHECKPOINT_DIR, max(checkpoints, key=lambda x: int(x.split("-")[1]))) if checkpoints else None

    training_args = TrainingArguments(
        output_dir=CHECKPOINT_DIR,
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        learning_rate=LEARNING_RATE,
        weight_decay=0.01,
        evaluation_strategy="steps",
        eval_steps=SAVE_STEPS,
        save_strategy="steps",
        save_steps=SAVE_STEPS,
        load_best_model_at_end=False,
        metric_for_best_model="accuracy",
        logging_dir=os.path.join(OUTPUT_DIR, "logs"),
        report_to="none",
        save_total_limit=SAVE_LIMIT,
        resume_from_checkpoint=find_latest_checkpoint(),
        greater_is_better=True,
    )

    # 6. Создание тренера
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        compute_metrics=lambda p: {"accuracy": (p.predictions.argmax(-1) == p.label_ids).mean()},
    )

    # 7. Обработка прерываний
    def handle_interrupt(signal, frame):
        print("\n⚠️ Сохраняю последнее состояние...")
        trainer.save_model(os.path.join(CHECKPOINT_DIR, "interrupt_save"))
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_interrupt)

    # 8. Запуск обучения
    try:
        print("🚀 Начало обучения")
        trainer.train(resume_from_checkpoint=training_args.resume_from_checkpoint)
    except Exception as e:
        print(f"⛔ Ошибка: {e}")
        trainer.save_model(os.path.join(CHECKPOINT_DIR, "crash_save"))
        raise

    # 9. Финализация
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"✅ Обучение завершено. Модель сохранена в {OUTPUT_DIR}")
