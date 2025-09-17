from playwright.sync_api import Page, expect #type: ignore

# Signup 
"""
Render signup page on GET /signup
"""

def test_get_sign_up_page(page, test_web_address, db_connection):
    db_connection.seed('seeds/Jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')

    expect(page).to_have_url(f"http://{test_web_address}/")

"""
Return error when POST /signup with already registered email
"""
def test_return_error_sign_up_already_registered(page, test_web_address, db_connection):
    db_connection.seed('seeds/Jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')
    
    page.goto(f"http://{test_web_address}/signup")
    
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')
    
    expect(page.locator("body")).to_have_text("Email already registered Login here"), 400

"""
Successfully register new user on POST /signup and redirect to home
"""

"""

# Login Tests
"Render login page on GET /login"

"Return error when POST /login with invalid email"

"Return error when POST /login with incorrect password"

"Successfully login with valid credentials on POST /login and redirect to home"

Protected Route Tests
"Redirect to login when accessing /protected without login"

"Access /protected successfully when logged in and display current user ID"

Logout Tests
"Logout user on /logout and redirect to home"

User Loader Tests
"Load user by user_id and return User object if user exists"

"Return None for user_loader if user_id does not exist"
"""