#main
import sys
from src.models import Product, User
from src.engine import RecommendationEngine # type: ignore

def generate_mock_catalog() -> list:
    """Returns an expanded mock dataset of 20 diverse products."""
    return [
        Product("p1", "MacBook Air M2", "Electronics", 4.8),
        Product("p2", "Sony WH-1000XM5", "Electronics", 4.7),
        Product("p3", "Nike Air Zoom", "Apparel", 4.5),
        Product("p4", "Clean Code Book", "Books", 4.9),
        Product("p5", "Breville Espresso Maker", "Home", 4.6),
        Product("p6", "Keychron K2 Keyboard", "Electronics", 4.4),
        Product("p7", "Under Armour T-Shirt", "Apparel", 4.2),
        Product("p8", "Samsung 4K Monitor", "Electronics", 4.5),
        Product("p9", "Algorithms Part 1", "Books", 4.8),
        Product("p10", "Dyson Vacuum Cleaner", "Home", 4.7),
        Product("p11", "Adidas Ultraboost", "Apparel", 4.6),
        Product("p12", "System Design Interview", "Books", 4.9),
        Product("p13", "Logitech MX Master 3", "Electronics", 4.8),
        Product("p14", "Levis 501 Jeans", "Apparel", 4.3),
        Product("p15", "Vitamix Blender", "Home", 4.8),
        Product("p16", "Introduction to Algorithms", "Books", 4.7),
        Product("p17", "Patagonia Fleece Jacket", "Apparel", 4.7),
        Product("p18", "Apple iPad Pro", "Electronics", 4.9),
        Product("p19", "Cast Iron Skillet", "Home", 4.6),
        Product("p20", "The Pragmatic Programmer", "Books", 4.8)
    ]

def display_menu() -> None:
    print("\n" + "=" * 55)
    print(" 🛒 E-COMMERCE RECOMMENDATION ENGINE CLI ")
    print("=" * 55)
    print("1. Browse Catalog & Interact")
    print("2. View Current User Profile")
    print("3. Generate Recommendations")
    print("4. Exit System")
    print("=" * 55)

def run_cli() -> None:
    engine = RecommendationEngine()
    
    products_list = generate_mock_catalog()
    for product in products_list:
        engine.add_product(product)

    current_user = User("u1", "Guest User")
    engine.add_user(current_user)

    print(f"\nSystem Initialized. Engine loaded with {len(products_list)} products.")
    
    while True:
        display_menu()
        choice = input("Select sequence (1-4): ").strip()

        if choice == '1':
            print("\n--- 📦 Product Catalog ---")
            for idx, product in enumerate(products_list, start=1):
                print(f"[{idx:02d}] {product.name:<25} | {product.category:<12} | {product.rating}⭐")
            
            # Continuous interaction loop
            while True:
                prod_choice = input("\nEnter product number (or 0 to return to Menu): ").strip()
                
                if prod_choice in ['0', '00']:
                    break
                    
                try:
                    prod_idx = int(prod_choice) - 1
                    if 0 <= prod_idx < len(products_list):
                        selected_product = products_list[prod_idx]
                        
                        action_choice = input(f"Target: {selected_product.name} -> [1] View  [2] Cart  [3] Purchase: ").strip()
                        
                        action_map = {'1': 'view', '2': 'cart', '3': 'purchase'}
                        if action_choice in action_map:
                            action_str = action_map[action_choice]
                            engine.track_interaction(current_user.user_id, selected_product.product_id, action_str)
                            print(f"✅ Recorded: '{action_str}' for {selected_product.name}.")
                        else:
                            print("❌ Invalid action. Interaction cancelled.")
                    else:
                        print("❌ Invalid product number.")
                except ValueError:
                    print("❌ Invalid numeric input.")

        elif choice == '2':
            print(f"\n--- 👤 User Profile: {current_user.name} ---")
            views = [engine.products[pid].name for pid in current_user.view_history]
            carts = [engine.products[pid].name for pid in current_user.cart]
            purchases = [engine.products[pid].name for pid in current_user.purchase_history]

            print(f"Viewed:    {', '.join(views) if views else 'None'}")
            print(f"In Cart:   {', '.join(carts) if carts else 'None'}")
            print(f"Purchased: {', '.join(purchases) if purchases else 'None'}")

        elif choice == '3':
            print("\n--- 🎯 Top 5 Personalized Recommendations ---")
            recommendations = engine.generate_recommendations(current_user.user_id, top_n=5)
            
            if not recommendations:
                print("Engine requires user interaction to generate affinity profiles.")
            else:
                for rank, (score, product) in enumerate(recommendations, start=1):
                    print(f"{rank}. {product.name:<25} | {product.category:<12} | Score: {score:.1f}")

        elif choice == '4':
            print("\nShutting down engine. Goodbye!")
            sys.exit(0)

        else:
            print("❌ Invalid selection. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    run_cli()