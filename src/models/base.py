class BaseRecommender:
    def recommend_for_user(self, user_id: int, k: int = 10):
        raise NotImplementedError

    def recommend_similar_items(self, item_id: int, k: int = 10):
        raise NotImplementedError
