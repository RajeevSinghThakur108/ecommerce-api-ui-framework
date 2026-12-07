from config.config_reader import ConfigReader
class AuthApi:
    """API endpoints related to user authentication (login & registration)."""

    def __init__(self, api_client):
        self.api_client = api_client

    def login_user(self, email: str, password: str):
        return self.api_client.post("/verifyLogin" , 
        data = {
            "email": email,
            "password" : password
        }
        )

    def get_user_profile(self, email: str):
        return self.api_client.get("/getUserDetailByEmail" ,
        params={"email": email}
        )
