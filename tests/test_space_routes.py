from playwright.sync_api import Page, expect

def test_list_a_new_space_adds_new_space(page, test_web_address, db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    # page.set_default_timeout(1000)
    # Create a new user
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')
    
    # List new space
    page.goto(f"http://{test_web_address}/")
    page.click("text=List Space")
    page.fill('input[name=name]', "Beautiful relaxing space") 
    page.fill('input[name=description]', "A nice big relaxing space to vibe") 
    page.fill('input[name=price_per_night]', "75")
    page.fill('input[name=available_from]', "2026-03-22")
    page.fill('input[name=available_until]', "2026-03-28")
    page.click('text=List space') 
    page.click("text=Beautiful relaxing space") 
    spaces_tag = page.locator(".t-space-container")
    expect(spaces_tag).to_have_text(
        "Beautiful relaxing space\n"
        "A nice big relaxing space to vibe\n"
        "£75.00 per night\n"
        "Available from: 2026-03-22 until 2026-03-28"
    )
