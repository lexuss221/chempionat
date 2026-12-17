import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

data = {
    "rewiev": [
        "Отличный товар очень понравился",
        "Ужасное качество товара",
        "Быстрая доставка рекомендую",
        "Товар пришел сломанный",
        "Очень хорошее качество",
        "Доставка ужасная товар поврежден",
        "Все понравилось буду заказывать еще",
        "Не рекомендую покупать",
        "Хороший товар за свои деньги",
        "Деньги потрачены зря",
        "Отличное качество быстрая доставка",
        "Товар плохой не понравился",
        "Покупкой очень довольна",
        "Ужасный товар хочу вернуть",
        "Все отлично рекомендую"
    ],
    "sentiment": [
        1, 0, 1, 0, 1,
        0, 1, 0, 1, 0,
        1, 0, 1, 0, 1
    ]
}

df = pd.DataFrame(data)
# print(df)
# print()
# print(f"Первые пять отзывов: {df[:5].head()}")
# print()
# print(f"Размерность: {df.shape}")
# print()
# print("Столбец с отзывами:", df["rewiev"], sep="\n")
# print()
# print("Количество положительных и отрицательных отзывов: ", df['sentiment'].value_counts(), sep="\n")
# print()

#vectorizer = TfidfVectorizer(max_features=10) только 10 признаков

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['rewiev'])

# print("Размерность: ", X.shape, sep="\n")
# print()
# print("Словарь всех признаков: ", vectorizer.get_feature_names_out())
# print()
# print("Первые пять строк и десять столбцов матрицы: ", X[:8, :10].toarray().round(2), sep="\n")
# print()

new_rewiev = ["Очень хороший товар"]
Y = vectorizer.transform(new_rewiev)

# print(X.shape)
# print()
# print(vectorizer.get_feature_names_out())
# print()
print(Y.toarray().round(2))
print()