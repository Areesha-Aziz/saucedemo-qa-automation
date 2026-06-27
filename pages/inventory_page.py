class InventoryPage:
    """Page Object for the SauceDemo product/inventory page."""

    def __init__(self, page):
        self.page = page
        self.page_title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.inventory_items = page.locator(".inventory_item")

    def add_item_to_cart_by_name(self, item_name: str):
        item = self.page.locator(".inventory_item", has_text=item_name)
        item.locator("button", has_text="Add to cart").click()

    def remove_item_from_cart_by_name(self, item_name: str):
        item = self.page.locator(".inventory_item", has_text=item_name)
        item.locator("button", has_text="Remove").click()

    def sort_by(self, option_value: str):
        # option_value examples: "lohi" (price low-high), "hilo", "az", "za"
        self.sort_dropdown.select_option(option_value)

    def get_product_names(self):
        return self.page.locator(".inventory_item_name").all_inner_texts()

    def get_product_prices(self):
        prices_text = self.page.locator(".inventory_item_price").all_inner_texts()
        return [float(p.replace("$", "")) for p in prices_text]
