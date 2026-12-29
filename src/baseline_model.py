import pandas as pd

class BaselineModel:
    def __init__(self):
        self.popularity = None

    def train(self):
        sales = pd.read_csv("data/p110_daily_sales.csv", parse_dates=["date"])
        self.popularity = (
            sales.groupby("sku_id")["units"].mean()
            .sort_values(ascending=False)
        )
        return self.popularity

    def predict_popular(self, top_n=5):
        if self.popularity is None:
            self.train()
        return self.popularity.head(top_n)

    def sentiment_score(self, text):
        positive = ["good", "great", "love", "best", "excellent", "happy"]
        negative = ["bad", "poor", "worst", "hate", "terrible", "broken"]
        words = str(text).lower().split()
        return sum(w in positive for w in words) - sum(w in negative for w in words)

if __name__ == "__main__":
    model = BaselineModel()
    print("Top 5 popular SKUs (avg daily units):")
    print(model.predict_popular())
    print("Sentiment test:", model.sentiment_score("great product, love it"))