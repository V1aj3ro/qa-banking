from typing import Any, Mapping

import allure
from httpx import Client, URL, QueryParams, Response

from tests.context.base import build_http_test_headers


class HTTPTestClient:
    def __init__(self, client: Client):
        self.client = client

    def close(self) -> None:
        self.client.close()

    @staticmethod
    def _merge_headers(headers: Mapping[str, str] | None) -> dict[str, str] | None:
        merged = build_http_test_headers()
        if headers:
            merged.update(headers)

        return merged or None

    @allure.step("Make GET request to {url}")
    def get(
            self,
            url: URL | str,
            params: QueryParams | None = None,
            headers: Mapping[str, str] | None = None,
    ) -> Response:
        return self.client.get(
            url,
            params=params,
            headers=self._merge_headers(headers),
        )

    @allure.step("Make POST request to {url}")
    def post(
            self,
            url: URL | str,
            json: Any | None = None,
            headers: Mapping[str, str] | None = None,
    ) -> Response:
        return self.client.post(
            url,
            json=json,
            headers=self._merge_headers(headers),
        )
