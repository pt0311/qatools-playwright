from pages.base_page import BasePage

class ShopPage(BasePage):

    def all_products_link(self):

        return self.page.get_by_test_id ("shop-nav-all")

    def add_first_product(self):

        self.page.get_by_test_id("add-to-cart-1").click()

    def open_cart(self):

        self.page.get_by_test_id("nav-cart").click()

    def cart_count(self):

        return self.page.get_by_test_id("cart-count")

