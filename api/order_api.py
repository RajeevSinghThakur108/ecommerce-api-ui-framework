class OrderApi:
    """API endpoints related to cart, checkout, and order receipt."""

    def __init__(self, api_client):
        self.api_client = api_client

    def add_to_cart(self, product_id: int, quantity: int = 1):
        return self.api_client.post("/cart/add" , json ={
            "product_id" : product_id ,
            "quantity"   : quantity
        })

    def place_order(self, order_payload: dict):
        return self.api_client.post("/orders", json=order_payload) 

    def get_order_receipt(self, order_id: str):
        return self.api_client.get(f"/orders/{order_id}")
