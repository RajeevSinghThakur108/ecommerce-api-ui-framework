import pytest
from api.product_api import ProductApi
from utils.assertions import assert_status_code , assert_json_key_present



@pytest.mark.api
def test_get_all_products_api(api_client):
    product_api = ProductApi(api_client)
    response = product_api.get_all_products()
    assert_status_code(response , 200)
    body = response.json()
    assert_json_key_present(body, "products")
    assert len(body["products"]) > 0

   

@pytest.mark.api
def test_search_product_api(api_client, test_data):
    product_api = ProductApi(api_client)
    keyword = test_data["search"]["keyword"]
    response = product_api.search_product(keyword)
    assert_status_code(response , 200)
    body = response.json()
    assert_json_key_present(body, "products")
    assert len(body["products"]) > 0

  


  


  


  


  


  

