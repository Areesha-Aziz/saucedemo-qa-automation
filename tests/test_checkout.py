from playwright.sync_api import expect


def test_complete_checkout_with_valid_info(logged_in_page, inventory_page, checkout_page):
    """A full checkout with valid info should reach the order confirmation page."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.cart_link.click()
    checkout_page.go_to_checkout()
    checkout_page.fill_info("John", "Doe", "12345")
    checkout_page.finish_checkout()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


def test_checkout_missing_first_name_shows_error(logged_in_page, inventory_page, checkout_page):
    """Missing first name in checkout info should block progress with an error."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.cart_link.click()
    checkout_page.go_to_checkout()
    checkout_page.fill_info("", "Doe", "12345")
    expect(checkout_page.error_message).to_contain_text("First Name is required")


def test_checkout_missing_postal_code_shows_error(logged_in_page, inventory_page, checkout_page):
    """Missing postal code in checkout info should block progress with an error."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.cart_link.click()
    checkout_page.go_to_checkout()
    checkout_page.fill_info("John", "Doe", "")
    expect(checkout_page.error_message).to_contain_text("Postal Code is required")
