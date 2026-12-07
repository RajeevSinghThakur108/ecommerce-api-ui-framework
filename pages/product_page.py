class ProductPage:
    """Page Object for searching products and adding them to cart."""

    def __init__(self, page):
        """Initialize product page locators."""
        pass

    def open_products_page(self, base_url: str):
        """Navigate to products listing page."""
        pass

    def search_product(self, product_name: str):
        """Type product keyword in search input and submit search."""
        pass

    def get_search_results_count(self) -> int:
        """Return number of displayed product cards."""
        pass

    def add_product_to_cart(self, product_name: str):
        """Locate product by name and click Add to Cart."""
        pass

    def go_to_cart(self):
        """Click View Cart / Cart icon to open Cart page."""
        pass
