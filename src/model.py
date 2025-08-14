from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.linear_model import LogisticRegression
from sklearn.multioutput import MultiOutputClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sentence_transformers import SentenceTransformer

# Кастомный трансформер для BERT-эмбеддингов
class BERTTransformer(BaseEstimator, TransformerMixin):
    def __init__(self, model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'):
        self.model_name = model_name
        self.model = None

    def fit(self, X, y=None):
        if self.model is None:
            self.model = SentenceTransformer(self.model_name)
        return self

    def transform(self, X):
        return self.model.encode(X, show_progress_bar=False)

# Построение модели
def get_model(model_name='logistic'):
    if model_name == 'logistic':
        base_clf = LogisticRegression(max_iter=1000)
        transformer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2))
    elif model_name == 'naive_bayes':
        base_clf = MultinomialNB()
        transformer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2))
    elif model_name == 'random_forest':
        base_clf = RandomForestClassifier(n_estimators=100)
        transformer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2))
    elif model_name == 'bert_logistic':
        base_clf = LogisticRegression(max_iter=1000)
        transformer = BERTTransformer()
    else:
        raise ValueError(f"❌ Неизвестная модель: {model_name}")

    return Pipeline([
        ('transformer', transformer),
        ('clf', MultiOutputClassifier(base_clf))
    ])
