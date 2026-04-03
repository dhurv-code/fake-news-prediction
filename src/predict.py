import pickle
from src.preprocess import clean_text

model = pickle.load(open("models/model.pkl","rb"))
vectorizer = pickle.load(open("models/vectorizer.pkl","rb"))

def predict_news(news):

    news = clean_text(news)

    vec = vectorizer.transform([news])

    prediction = model.predict(vec)

    if prediction[0] == 1:
        return "Real News"
    else:
        return "Fake News"