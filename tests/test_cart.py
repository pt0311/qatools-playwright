from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.shop_page import ShopPage
from pages.cart_page import CartPage

def test_add_product_to_cart(page, env_url):


    home = HomePage(page)
    home.open_homepage(env_url)
    home.skip_tour()
    shop= ShopPage (page)
    home.go_to_shop()
    shop.add_first_product()
    shop.open_cart()
    cart= CartPage (page)
    expect (cart.first_row()).to_contain_text("Wireless Headphones")

  

