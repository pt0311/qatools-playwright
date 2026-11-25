import pytest
from config.settings import ENV_URLS

def pytest_addoption(parser):

    parser.addoption("--env", default="SIT")

@pytest.fixture
def env_url(request):
    env= request.config.getoption("--env")
    return ENV_URLS[env]
    
