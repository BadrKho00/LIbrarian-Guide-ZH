from pathlib import Path
import pandas as pd
from src.models.model_loader import load_popularity_model

DATA_PATH = Path("data/items_clean.csv")

class RecommendationService:
    def __init__(self):
        self.books_df = pd.read_csv(DATA_PATH)
        self.model = load_popularity_model(DATA_PATH)

    def recommend_for_user(self, user_id: int, k: int = 10):
        rec_ids = self.model.recommend_for_user(user_id, k)
        return self.books_df[self.books_df["book_id"].isin(rec_ids)]

    def recommend_similar_items(self, book_id: int, k: int = 10):
        rec_ids = self.model.recommend_similar_items(book_id, k)
        return self.books_df[self.books_df["book_id"].isin(rec_ids)]
