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
    
    def first_product_link(self):
        return self.page.get_by_test_id("product-link-1")

    def select_category(self, category_name):

        self.page.get_by_test_id("category-select").select_option(label=category_name)

    def results_count(self):

        return self.page.get_by_test_id("results-count")

    def search_products(self, search_text):
        
        self.page.get_by_test_id("search-input").fill(search_text)

