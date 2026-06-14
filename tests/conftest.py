import pytest
import requests

@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    yield s
    s.close()

@pytest.fixture(scope="session")
def base_url():
    return "http://jsonplaceholder.typicode.com"

