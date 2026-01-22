from cachetools import TTLCache, cached
from cachetools.keys import hashkey
import boto3
from .env_config import get_settings
from domain.exceptions import http_exceptions

client = boto3.client('ssm', region_name=get_settings().AWS_REGION)

# Cache with 30 minutes TTL (1800 seconds) and max 256 entries
# Adjust TTL based on your secret rotation policy
secrets_cache = TTLCache(maxsize=256, ttl=1800)


@cached(cache=secrets_cache, key=lambda secret_name: hashkey(secret_name))
def get_secret(secret_name: str) -> str:
    """
    Fetch secret from AWS SSM Parameter Store with caching.

    Secrets are cached for 30 minutes (1800 seconds) to reduce AWS API calls.
    The cache automatically expires entries after TTL and evicts least recently
    used entries when maxsize is reached.

    Args:
        secret_name: Name of the SSM parameter to fetch

    Returns:
        The secret value as a string

    Raises:
        ValueError: If secret is not found or there's an error fetching it
    """
    is_local = get_settings().PYTHON_ENV == 'local'
    if is_local:
        return secret_name
    try:
        response = client.get_parameter(Name=secret_name, WithDecryption=True)
        return response['Parameter']['Value']
    except client.exceptions.ParameterNotFound:
        raise http_exceptions.not_found_exception(
            f"Secret {secret_name} not found")
    except Exception as e:
        raise http_exceptions.internal_server_error_exception(
            f"Error getting secret {secret_name}: {e}")
