from playwright.sync_api import Page, expect  # type: ignore

# ============================
# Signup Tests
# ============================

def test_register_new_user_in_sign_up(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    # Fill the form
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    # Expect redirect to homepage
    expect(page).to_have_url(f"http://{test_web_address}/")


def test_return_error_sign_up_already_registered(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    # First registration
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    page.goto(f"http://{test_web_address}/logout")
    
    # Try to register again with same email
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    # Expect error message on the page
    # expect(page.locator("p-4.rounded.lg")).to_have_text("Email already registered")
    expect(page.get_by_text("Email already registered")).to_be_visible()


# ============================
# Login Tests
# ============================

def test_successful_user_log_in(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')

    # First, signup
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    # Logout
    page.click("text=Logout")

    # Login
    page.goto(f"http://{test_web_address}/login")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.click("button[type='submit']")

    expect(page).to_have_url(f"http://{test_web_address}/")


def test_return_error_invalid_email(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')

    page.goto(f"http://{test_web_address}/login")
    page.fill("input#email", "nonexistent@example.com")
    page.fill("input#password", "password1@")
    page.click("button[type='submit']")

    expect(page.get_by_text("User does not exist")).to_be_visible()


def test_return_error_invalid_password(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')

    # Signup
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    # Logout
    page.click("text=Logout")

    # Login with wrong password
    page.goto(f"http://{test_web_address}/login")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "wrongpass1@")
    page.click("button[type='submit']")

    expect(page.get_by_text("Invalid credentials")).to_be_visible()


# ============================
# Logout Test
# ============================

def test_successful_user_log_out(page: Page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')

    # Signup
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input#email", "user@example.com")
    page.fill("input#password", "password1@")
    page.fill("input#name", "John Doe")
    page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
    page.fill("input#phone", "01234567890")
    page.click("button[type='submit']")

    # Logout
    page.click("text=Logout")
    expect(page).to_have_url(f"http://{test_web_address}/")
