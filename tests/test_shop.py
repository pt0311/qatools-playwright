from playwright.sync_api import expect


def test_filter_products_by_category(shop_page):

    shop_page.select_category("Electronics")
    expect(shop_page.results_count()).to_have_text("Showing 3 of 3 products")
        
def test_search_products(shop_page, env_url):
        
    shop_page.search_products("Wireless Headphones")
    expect(shop_page.results_count()).to_have_text("Showing 1 of 1 products")

def test_no_product_match (shop_page, env_url):
    
        shop_page.search_products("Electronics")
        expect(shop_page.results_count()).to_have_text("Showing 0 of 0 products")

        



        
