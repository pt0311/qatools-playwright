from pages.base_page import BasePage

class CartPage(BasePage):


    def first_row(self):
        return self.page.get_by_test_id("cart-row-1")

    