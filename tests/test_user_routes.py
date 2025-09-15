from playwright.sync_api import Page, expect
# sign up page renders correclty

def test_user_can_sign_up(db_connection, page, test_web_address):
    db_connection.seed('seeds/jaloya_seed.sql')
    page.goto(f"http://{test_web_address}/signup")
    
    page.fill("input[name='username']", "username")
    page.fill("input[name='password']", "password")
    
    page.click('button[type="submit"]')

    expect(page).to_have_url("**session**")


    
    
    
    
    
    
    
# sign up creates user - valid
# sign up creates user - invalid username
# sign up creates user - invalid password
# sign up creates user - invalid username/password
