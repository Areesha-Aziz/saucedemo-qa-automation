class CheckoutPage:
    """Page Object for the SauceDemo checkout flow (steps 1 and 2)."""

    def __init__(self, page):
        self.page = page
        # Step 1: info form
        self.first_name_input = page.locator("#first-name")
        self.last_name_input = page.locator("#last-name")
        self.postal_code_input = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.error_message = page.locator("[data-test='error']")
        # Step 2: overview
        self.finish_button = page.locator("#finish")
        self.complete_header = page.locator(".complete-header")

    def go_to_checkout(self):
        self.page.locator(".checkout_button").click()

    def fill_info(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()
