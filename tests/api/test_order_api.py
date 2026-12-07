import pytest
from unittest.mock import MagicMock
from api.order_api import OrderApi
from utils.assertions import assert_status_code , assert_json_key_present


@pytest.mark.api
def test_add_to_cart_api(api_client , monkeypatch):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"message": "Added to cart", "product_id": 1}
    monkeypatch.setattr(api_client, "post", MagicMock(return_value=mock_response))
    response = OrderApi(api_client).add_to_cart(1, 2)
    assert_status_code(response, 200)
    body = response.json()
    assert_json_key_present(body, "message")

@pytest.mark.api
def test_place_order_and_receipt_api(api_client, test_data, monkeypatch):
    order_mock = MagicMock()
    order_mock.status_code = 201
    order_mock.json.return_value = {"order_id": "ORD-101", "status": "CONFIRMED"}
    receipt_mock = MagicMock()
    receipt_mock.status_code = 200
    receipt_mock.json.return_value = {"order_id": "ORD-101", "total": 500}
    monkeypatch.setattr(api_client, "post", MagicMock(return_value=order_mock))
    monkeypatch.setattr(api_client, "get", MagicMock(return_value=receipt_mock))
    order_api = OrderApi(api_client)
    order_res = order_api.place_order(test_data["checkout"])
    assert_status_code(order_res, 201)
    order_id = order_res.json()["order_id"]
    receipt_res = order_api.get_order_receipt(order_id)
    assert_status_code(receipt_res, 200)
    assert receipt_res.json()["order_id"] == order_id


    
    
    
