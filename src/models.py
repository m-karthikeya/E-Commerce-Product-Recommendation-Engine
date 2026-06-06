#models
from typing import Set

class Product:
    """
    Represents a product within the e-commerce catalog.

    Attributes:
        product_id (str): Unique identifier for the product.
        name (str): Display name of the product.
        category (str): Categorical classification of the product.
        rating (float): Average customer rating out of 5.0.
    """
    def __init__(self, product_id: str, name: str, category: str, rating: float) -> None:
        self.product_id = product_id
        self.name = name
        self.category = category
        self.rating = rating

    def __repr__(self) -> str:
        return f"{self.name} ({self.category} - {self.rating:.1f}⭐)"


class User:
    """
    Represents an e-commerce user and their interaction history.

    Attributes:
        user_id (str): Unique identifier for the user.
        name (str): Display name of the user.
        view_history (Set[str]): Set of product IDs the user has viewed.
        cart (Set[str]): Set of product IDs the user has added to their cart.
        purchase_history (Set[str]): Set of product IDs the user has purchased.
    """
    def __init__(self, user_id: str, name: str) -> None:
        self.user_id = user_id
        self.name = name
        self.view_history: Set[str] = set()
        self.cart: Set[str] = set()
        self.purchase_history: Set[str] = set()