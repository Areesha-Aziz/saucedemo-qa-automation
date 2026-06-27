from playwright.sync_api import expect


def test_add_single_item_to_cart(logged_in_page, inventory_page):
    """Adding one item should update the cart badge to '1'."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    expect(inventory_page.cart_badge).to_have_text("1")


def test_add_multiple_items_to_cart(logged_in_page, inventory_page):
    """Adding two different items should update the cart badge to '2'."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_item_to_cart_by_name("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).to_have_text("2")


def test_remove_item_from_cart(logged_in_page, inventory_page):
    """Removing an added item should clear the cart badge entirely."""
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.remove_item_from_cart_by_name("Sauce Labs Backpack")
    expect(inventory_page.cart_badge).to_have_count(0)


def test_sort_products_price_low_to_high(logged_in_page, inventory_page):
    """Sorting by price low-to-high should return prices in ascending order."""
    inventory_page.sort_by("lohi")
    prices = inventory_page.get_product_prices()
    assert prices == sorted(prices), f"Prices not sorted ascending: {prices}"


def test_sort_products_name_z_to_a(logged_in_page, inventory_page):
    """Sorting Z-A should return product names in descending alphabetical order."""
    inventory_page.sort_by("za")
    names = inventory_page.get_product_names()
    assert names == sorted(names, reverse=True), f"Names not sorted descending: {names}"
