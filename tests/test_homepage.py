from playwright.sync_api import expect
from pages.home_page import HomePage
import pytest

@pytest.mark.smoke

def test_open_homepage(page, env_url):

   home = HomePage(page)
   home.open_homepage(env_url)
   #home.skip_tour()
   expect(page).to_have_url(env_url)
   #home.go_to_shop()
   

