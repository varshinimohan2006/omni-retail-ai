"""Data pipeline: load, clean and feature-engineer retail CSVs."""
import pandas as pd

class DataPipeline:
    def load_clickstream(self):
        return pd.read_csv("data/aiml_ecommerce_clickstream.csv")

    def load_reviews(self):
        return pd.read_csv("data/aiml_product_reviews.csv")

    def load_inventory(self):
        return pd.read_csv("data/p110_skus.csv")

    def clean_data(self, df):
        return df.drop_duplicates().dropna(how="all")

    def merge_features(self):
        click = self.clean_data(self.load_clickstream())
        reviews = self.clean_data(self.load_reviews())
        inventory = self.clean_data(self.load_inventory())
        print(f"Loaded: {len(click)} clickstream + {len(reviews)} reviews + {len(inventory)} inventory")
        return click, reviews, inventory

if __name__ == "__main__":
    DataPipeline().merge_features()