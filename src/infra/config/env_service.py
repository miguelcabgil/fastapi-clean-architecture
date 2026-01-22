from .env_config import get_settings
from domain.config import IEnvService
from .secrets_service import get_secret


class EnvService(IEnvService):
    def __init__(self):
        self.settings = get_settings()

    def get_is_local(self) -> bool:
        return self.settings.PYTHON_ENV == 'local'

    def get_is_production(self) -> bool:
        return self.settings.PYTHON_ENV == 'production'

    def get_is_development(self) -> bool:
        return self.settings.PYTHON_ENV == 'development'

    def get_postgres_url(self) -> str:
        return get_secret(self.settings.POSTGRES_URL)

    def get_auth0_domain(self) -> str:
        return self.settings.AUTH0_DOMAIN

    def get_auth0_api_audience(self) -> str:
        return self.settings.AUTH0_API_AUDIENCE
