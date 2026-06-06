#engine
import heapq
from typing import Dict, List, Tuple, Optional
from src.models import Product, User # type: ignore

class RecommendationEngine:
    """
    A content-based recommendation engine utilizing weighted interaction 
    scoring and priority queues for top-N product retrieval.
    """
    def __init__(self) -> None:
        self.products: Dict[str, Product] = {}
        self.users: Dict[str, User] = {}

    def add_product(self, product: Product) -> None:
        """Registers a product in the engine's catalog."""
        self.products[product.product_id] = product

    def add_user(self, user: User) -> None:
        """Registers a user in the engine."""
        self.users[user.user_id] = user

    def track_interaction(self, user_id: str, product_id: str, action_type: str) -> None:
        """Records a user interaction with a specific product."""
        user: Optional[User] = self.users.get(user_id)
        if not user or product_id not in self.products:
            return

        if action_type == 'view':
            user.view_history.add(product_id)
        elif action_type == 'cart':
            user.cart.add(product_id)
        elif action_type == 'purchase':
            user.purchase_history.add(product_id)

    def generate_recommendations(self, user_id: str, top_n: int = 5) -> List[Tuple[float, Product]]:
        """
        Calculates and retrieves the highest-scoring product recommendations 
        for a given user based on their interaction history.
        """
        user: Optional[User] = self.users.get(user_id)
        if not user:
            return []

        preferred_categories: Dict[str, float] = {}

        def tally_categories(item_set: set, weight: float) -> None:
            for pid in item_set:
                cat = self.products[pid].category
                preferred_categories[cat] = preferred_categories.get(cat, 0.0) + weight

        tally_categories(user.purchase_history, 5.0)
        tally_categories(user.cart, 3.0)
        tally_categories(user.view_history, 1.0)

        recommendation_heap: List[Tuple[float, str, Product]] = []

        for pid, product in self.products.items():
            if pid in user.purchase_history:
                continue

            score = product.rating
            if product.category in preferred_categories:
                score += preferred_categories[product.category]

            if len(recommendation_heap) < top_n:
                heapq.heappush(recommendation_heap, (score, pid, product))
            else:
                heapq.heappushpop(recommendation_heap, (score, pid, product))

        top_products = sorted(recommendation_heap, key=lambda x: x[0], reverse=True)
        return [(item[0], item[2]) for item in top_products]