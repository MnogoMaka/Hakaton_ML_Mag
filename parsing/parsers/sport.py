import twint
import pandas as pd

# Список хештегов для спорта
sports_hashtags = ["#спорт"]

# Создаём пустой датафрейм для сбора данных
df = pd.DataFrame(columns=["tweet", "category"])

# Функция для сбора твитов по хештегам
def collect_tweets(hashtags, category):
    c = twint.Config()
    c.Limit = 3000
    c.Store_object = True
    c.Lang = "ru"  # Только русскоязычные твиты
    c.Search = hashtags[0]
    twint.run.Search(c)
        
        # Сохраняем твиты в список с категорией
    for tweet in twint.output.tweets_list:
        df.loc[len(df)] = [tweet.tweet, category]

# Собираем твиты по хештегам для спорта
collect_tweets(sports_hashtags, "спорт")

# Сохраняем в CSV
df.to_csv("sports_tweets.csv", index=False)

print("Сбор твитов завершён!")