from pages.base_page import BasePage


class HomePage(BasePage):

    def open_homepage(self, url):

        self.open_page(url)
    #def skip_tour(self):
     #   self.page.get_by_test_id("tour-skip").click()
    def go_to_shop(self):
        self.page.get_by_test_id("cta-shop").click()

    

