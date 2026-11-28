from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

from tests.tools.config.grpc import GRPCClientTestConfig
from tests.tools.config.http import HTTPClientTestConfig


class TestSettings(BaseSettings):
    """Test-run configuration.

    Values can be overridden with environment variables, e.g.
    ``GATEWAY_HTTP_CLIENT.URL=http://localhost:8003``. The file ``tests/.env``
    only provides local defaults and is not required in CI.
    """

    model_config = SettingsConfigDict(
        extra="ignore",
        env_file=Path(__file__).parent / ".env",
        env_file_encoding="utf-8",
        env_nested_delimiter=".",
        case_sensitive=False,
    )

    gateway_http_client: HTTPClientTestConfig
    gateway_grpc_client: GRPCClientTestConfig


@lru_cache(maxsize=1)
def get_test_settings() -> TestSettings:
    """Return test settings, instantiated lazily and only once."""

    return TestSettings()
