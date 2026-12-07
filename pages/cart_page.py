class CartPage:
    """Page Object for Shopping Cart verification and checkout navigation."""

    def __init__(self, page):
        """Initialize cart page locators."""
        pass

    def is_product_in_cart(self, product_name: str) -> bool:
        """Verify specified product appears in the cart table."""
        pass

    def get_cart_item_quantity(self, product_name: str) -> int:
        """Return quantity of a product in the cart."""
        pass

    def remove_product_from_cart(self, product_name: str):
        """Remove a product from the cart."""
        pass

    def proceed_to_checkout(self):
        """Click Proceed To Checkout button."""
        pass
