from playwright.sync_api import expect
from pages.cart_page import CartPage
import pytest

@pytest.mark.smoke


def test_add_product_to_cart(page, shop_page, env_url):

    expect(shop_page.all_products_link()).to_have_text("All products")
    expect(page).to_have_url(env_url + "qashop/products")
    expect(shop_page.first_product_link()).to_have_text("Wireless Headphones")

    shop_page.add_first_product()
    expect(shop_page.cart_count()).to_have_text("1")

    shop_page.open_cart()
    cart = CartPage(page)
    expect(cart.first_row()).to_contain_text("Wireless Headphones")
  

