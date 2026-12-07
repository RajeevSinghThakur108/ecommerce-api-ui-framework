import pytest 
from api.auth_api import AuthApi
from config.config_reader import ConfigReader
from utils.assertions import assert_status_code, assert_json_key_present


@pytest.mark.api
def test_valid_login_api(api_client):
    creds = ConfigReader.get_credentials()
    response = AuthApi(api_client).login_user(creds["email"], creds["password"])
    assert_status_code(response, 200)
    body = response.json()
    assert_json_key_present(body, "responseCode")
    assert body["responseCode"] == 200

@pytest.mark.api
def test_invalid_login_api(api_client, test_data):
    invalid = test_data["invalid_user"]
    response = AuthApi(api_client).login_user(invalid["email"], invalid["password"])
    assert_status_code(response, 200) 
    body = response.json()
    assert body["responseCode"] == 404

  

  

  

  


