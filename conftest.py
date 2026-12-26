import pytest
from config.settings import ENV_URLS
from pages.home_page import HomePage
from pages.shop_page import ShopPage

def pytest_addoption(parser):

    parser.addoption("--env", default="SIT", choices=["SIT", "UAT", "PROD"])

@pytest.fixture
def env_url(request):
    env= request.config.getoption("--env")
    return ENV_URLS[env]

@pytest.fixture
def shop_page(page, env_url):
    home = HomePage(page)
    home.open_homepage(env_url)
    home.go_to_shop()

    return ShopPage(page)
