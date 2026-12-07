class CheckoutPage:
    """Page Object for Checkout, Payment, and Order Receipt verification."""

    def __init__(self, page):
        """Initialize checkout and receipt locators."""
        pass

    def verify_delivery_address(self) -> bool:
        """Verify shipping/delivery address section is visible."""
        pass

    def enter_order_comment(self, comment: str):
        """Enter optional order comment before placing order."""
        pass

    def click_place_order(self):
        """Click Place Order button."""
        pass

    def fill_payment_details(self, name_on_card: str, card_number: str, cvc: str, exp_month: str, exp_year: str):
        """Fill payment card details and submit payment."""
        pass

    def is_order_confirmed(self) -> bool:
        """Verify order confirmation message is displayed."""
        pass

    def get_order_receipt_details(self) -> dict:
        """Extract order confirmation text / invoice / receipt summary."""
        pass
