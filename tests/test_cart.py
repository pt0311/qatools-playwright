from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.shop_page import ShopPage

def test_add_product_to_cart(page, env_url):


    home = HomePage(page)
    home.open_homepage(env_url)
    home.skip_tour()
    shop= ShopPage (page)
    home.go_to_shop()
    shop.add_first_product()
    shop.open_cart()
    expect(page.get_by_test_id("cart-row-1")).to_contain_text("Wireless Headphones")

