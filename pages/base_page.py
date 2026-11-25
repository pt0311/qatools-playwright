class BasePage:

    def __init__(self, page):

        self.page = page

    def open_page(self, url):

        self.page.goto(url)
