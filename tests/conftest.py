import pytest
from api.base_api_client import BaseApiClient
from utils.data_loader import load_json


def pytest_runtest_makereport(item, call):
    """Pytest hook to capture test outcome for screenshot-on-failure."""
    pass

@pytest.fixture(scope="function")
def api_client():
    client = BaseApiClient()
    yield client
    client.session.close() 



def browser_instance():
    """Fixture: launch Playwright browser once per session."""
    pass


def page(browser_instance, request):
    """Fixture: create isolated BrowserContext & Page per test; screenshot on failure."""
    pass

@pytest.fixture(scope="session")
def test_data():
    return load_json("ecommerce_data.json")
