from abc import ABC, abstractmethod

"""
Interface for the environment service.
"""


class IEnvService(ABC):
    @abstractmethod
    def get_is_local(self) -> bool:
        """
        Get the environment is local.
        """
        raise NotImplementedError()

    @abstractmethod
    def get_is_production(self) -> bool:
        """
        Get the environment is production.
        """
        raise NotImplementedError()

    @abstractmethod
    def get_is_development(self) -> bool:
        """
        Get the environment is development.
        """
        raise NotImplementedError()

    @abstractmethod
    def get_postgres_url(self) -> str:
        """
        Get the postgres database url.
        """
        raise NotImplementedError()

    @abstractmethod
    def get_auth0_domain(self) -> str:
        """
        Get the auth0 domain.
        """
        raise NotImplementedError()

    @abstractmethod
    def get_auth0_api_audience(self) -> str:
        """
        Get the auth0 api audience. This is used to validate the token in the api.
        """
        raise NotImplementedError()
