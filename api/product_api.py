class ProductApi:
    

    def __init__(self, api_client):
        self.api_client = api_client

    def get_all_products(self):
        return self.api_client.get("/productsList")

    def search_product(self, product_name: str):
        return self.api_client.post("/searchProduct" , data={
            "search_product": product_name
        })
