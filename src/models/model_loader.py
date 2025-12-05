import pandas as pd
from pathlib import Path
from typing import List
from .base import BaseRecommender

class PopularityRecommender(BaseRecommender):
    def __init__(self, df: pd.DataFrame):
        self.df = df.sort_values("popularity", ascending=False)

    def recommend_for_user(self, user_id: int, k: int = 10) -> List[int]:
        return self.df.head(k)["book_id"].tolist()

    def recommend_similar_items(self, book_id: int, k: int = 10) -> List[int]:
        return self.df.head(k)["book_id"].tolist()

def load_popularity_model(path: Path) -> BaseRecommender:
    df = pd.read_csv(path)
    return PopularityRecommender(df)
