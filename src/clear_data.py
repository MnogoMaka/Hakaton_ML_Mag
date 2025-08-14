import regex  # Используем улучшенную библиотеку regex
from nltk.corpus import stopwords
import pymorphy3
import nltk

def preprocess_text(text):

    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        print("⏳ Скачивание стоп-слов NLTK...")
        nltk.download('stopwords', quiet=True)

    # Инициализация инструментов
    morph = pymorphy3.MorphAnalyzer()
    stopwords_ru = set(stopwords.words('russian'))

    # 1. Приведение к нижнему регистру
    text = text.lower()
    
    # 2. Удаление всего, кроме кириллических символов и пробелов
    text = regex.sub(r'[^\p{Cyrillic}\s]', ' ', text, flags=regex.UNICODE)
    
    # 3. Удаление лишних пробелов и обрезка
    text = regex.sub(r'\s+', ' ', text).strip()
    
    # 4. Токенизация и фильтрация стоп-слов
    tokens = [
        word for word in text.split() 
        if word not in stopwords_ru and len(word) > 2  # Доп. фильтр по длине
    ]
    
    # 5. Лемматизация с кешированием
    cache = {}
    lemmas = []
    for token in tokens:
        if token in cache:
            lemmas.append(cache[token])
        else:
            parsed = morph.parse(token)[0]
            lemma = parsed.normal_form
            cache[token] = lemma
            lemmas.append(lemma)
    
    return ' '.join(lemmas)
