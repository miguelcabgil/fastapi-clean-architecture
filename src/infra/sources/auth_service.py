
from infra.config.env_service import EnvService
from fastapi_plugin.fast_api_client import Auth0FastAPI


env_service = EnvService()

class AuthService:
    def __init__(self):
        self.client = Auth0FastAPI(
            domain=env_service.get_auth0_domain(),
            audience=env_service.get_auth0_api_audience()
        )


auth_service = AuthService()
