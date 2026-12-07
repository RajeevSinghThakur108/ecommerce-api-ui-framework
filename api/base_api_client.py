from config.config_reader import ConfigReader
from utils.logger import get_logger
import requests as r
class BaseApiClient:

    def __init__(self):
        self.session = r.Session()
        self.base_url = ConfigReader.get_base_api_url().rstrip("/")
        self.session.headers.update({
            "Accept" : "application/json",
        })
        self.logger = get_logger("BaseApiClient")

    def set_auth_token(self, token: str):
        self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    def _request(self, method: str, endpoint: str, **kwargs):
        # url = self.base_url + endpoint
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        self.logger.info(f"{method} Request: {url}")
        try:
            response = self.session.request(
                method = method ,
                url = url,
                timeout = 30,
                **kwargs
            )
            self.logger.info(f"Response Status: {response.status_code}")
            return response
        except r.exceptions.RequestException as e:
            self.logger.error(f"Request Failed: {e}")
            raise


    def get(self,endpoint:str , **kwargs):
        return self._request("GET", endpoint , **kwargs)
    
    def post(self , endpoint:str  , **kwargs):
        return self._request("POST" , endpoint , **kwargs)

    def put(self , endpoint , **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def patch(self,endpoint:str , **kwargs):
        return self._request("PATCH" , endpoint ,**kwargs)

    def delete(self, endpoint:str , **kwargs):
        return self._request("DELETE" , endpoint, **kwargs)

    
