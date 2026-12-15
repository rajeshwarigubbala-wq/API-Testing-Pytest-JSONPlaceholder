"""The `api` fixture: one HTTP session for all tests, with a base URL, a timeout and a short pause between requests."""
import os
import time

import pytest
import requests

BASE_URL = os.environ.get("API_BASE_URL", "https://jsonplaceholder.typicode.com")
MAX_RESPONSE_MS = int(os.environ.get("MAX_RESPONSE_MS", "10000"))
PAUSE_SECONDS = 0.2  # be polite: this is a free shared service


class Api:
    def __init__(self, session: requests.Session):
        self.session = session

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        time.sleep(PAUSE_SECONDS)
        return self.session.request(method, BASE_URL + path, timeout=10, **kwargs)

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)

    @staticmethod
    def assert_fast(response: requests.Response) -> None:
        ms = response.elapsed.total_seconds() * 1000
        assert ms < MAX_RESPONSE_MS, f"{response.request.method} {response.url} took {ms:.0f} ms (limit {MAX_RESPONSE_MS} ms)"


@pytest.fixture(scope="session")
def api():
    with requests.Session() as session:
        session.headers.update({"Accept": "application/json"})
        yield Api(session)
