from src.predict import predict_news

news = input("Enter news text: ")

result = predict_news(news)

print("Prediction:", result)