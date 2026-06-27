from playwright.sync_api import expect


def test_valid_login(login_page, page):
    """A valid user should reach the inventory page after login."""
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_invalid_password_shows_error(login_page):
    """An incorrect password should show an error and stay on login page."""
    login_page.goto()
    login_page.login("standard_user", "wrong_password")
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("do not match")


def test_locked_out_user_shows_error(login_page):
    """A locked-out user should be blocked with a clear error message."""
    login_page.goto()
    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error_message).to_contain_text("locked out")


def test_empty_credentials_shows_error(login_page):
    """Submitting the form with no username/password should show an error."""
    login_page.goto()
    login_page.login("", "")
    expect(login_page.error_message).to_contain_text("Username is required")


def test_empty_password_shows_error(login_page):
    """Submitting with username but no password should show an error."""
    login_page.goto()
    login_page.login("standard_user", "")
    expect(login_page.error_message).to_contain_text("Password is required")
