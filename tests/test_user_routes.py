from playwright.sync_api import Page, expect #type: ignore

# Signup 
"""
Successfully register new user on POST /signup and redirect to home
"""
def test_register_new_user_in_sign_up(page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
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
    db_connection.seed('seeds/jaloya_seed.sql')
    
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

# Login Tests
"""
Successfully login with valid credentials on POST /login and redirect to home
"""
def test_successfull_user_log_in(page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')

    page.click('text=Logout')
    
    page.goto(f"http://{test_web_address}/login")
    
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.click('button[type="submit"]')
    
    expect(page).to_have_url(f"http://{test_web_address}/")
    
"""
Return error when POST /login with invalid email
"""
def test_return_error_invalid_email(page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/login")
    
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.click('button[type="submit"]')
    
    expect(page).to_have_url(f"http://{test_web_address}/login")
    expect(page.locator("body")).to_have_text("User does not exist Sign Up"), 400

"""
"Return error when POST /login with incorrect password"
"""
def test_return_error_invalid_password(page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')

    page.click('text=Logout')
    
    page.goto(f"http://{test_web_address}/login")
    
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "bassword1@")
    page.click('button[type="submit"]')
    
    expect(page.locator("body")).to_have_text("Invalid credentials Try again"), 400

# Logout Tests

"""
Logout user on /logout and redirect to home
"""
def test_successfull_user_log_out(page, test_web_address, db_connection):
    db_connection.seed('seeds/jaloya_seed.sql')
    
    page.goto(f"http://{test_web_address}/signup")

    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')

    page.click('text=Logout')
    expect(page).to_have_url(f"http://{test_web_address}/")
    