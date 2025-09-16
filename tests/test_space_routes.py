from playwright.sync_api import Page, expect

def test_list_a_new_space_adds_new_space(page, test_web_address, db_connection):
    page.set_default_timeout(1000)
    db_connection.seed("seeds/jaloya_seed.sql")
    page.goto(f"http://{test_web_address}/homepage")
    page.click("text=List Space")
    page.fill('input[name=name]', "Beautiful relaxing space") 
    page.fill('input[name=description]', "A nice big relaxing space to vibe") 
    page.fill('input[name=price_per_night]', "75")
    page.fill('input[name=available_from]', "2026-03-22")
    page.fill('input[name=available_until]', "2026-03-28")
    page.click('text=List space') 
    page.click("text=My Spaces")
    page.click("text=Beautiful relaxing space") 
    spaces_tag = page.locator(".t-spaces") 
    expect(spaces_tag).to_have_text(
        "Beautiful relaxing space\n"
        "A nice big relaxing space to vibe\n"
        "£75 per night\n"
        "Available from: 22/03/2026 until 28/03/2026"
    )
