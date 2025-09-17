from playwright.sync_api import Page, expect

# GET /my-spaces
#Should return code 200 and have my spaces text for the correct template 
# FIXME:
# def test_get_my_spaces_route(web_client):
    
#     response = web_client.get('/my-spaces/')
#     assert response.status_code == 200 
#     response.text == "My Spaces"

# GET /list-a-space
# Should return 200 and the form should show. 
# FIXME:
# def test_list_a_space(web_client):
#     response = web_client.get('/list-a-space')
#     assert response.status_code == 200
#     expected_texts = [
#         "List a space",
#         "Space name",
#         "Space Description",
#         "Price per night",
#         "Available from",
#         "Available until"
#     ]
#     for text in expected_texts:
#         assert text in response.text

#Valid space gets checked 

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


def test_list_a_new_space_with_valid_until_date_before_from(page, test_web_address, db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    page.set_default_timeout(1000)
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
    page.fill('input[name=available_from]', "2025-09-22")
    page.fill('input[name=available_until]', "2025-09-20")
    page.click('text=List space') 
    error = page.locator(".error")
    expect(error).to_have_text(
        "'Available from' date cannot be after 'Available until' date."
    )

# GET /my-spaces/<id>
# FIXME:
# def test_my_spaces(web_client):
#     response = web_client.get('/my-spaces')
#     assert response.status_code == 200
#     expected_texts = [
#         "My Spaces"
#     ]
#     for text in expected_texts:
#         assert text in response.text


#Edit a space edits a current exisiting space. 
def test_edit_space_updated_db(page, test_web_address, db_connection):
    db_connection.seed("seeds/jaloya_seed.sql")
    # page.set_default_timeout(1000)
    page.goto(f"http://{test_web_address}/signup")
    page.fill("input[name='email']", "user@example.com")
    page.fill("input[name='password']", "password1@")
    page.fill("input[name='name']", "name")
    page.fill("input[name='dob']", "2000-10-10")
    page.fill("input[name='phone']", '01234567890')
    page.click('button[type="submit"]')
    
    page.goto(f"http://{test_web_address}/")
    page.click("text=List Space")
    page.fill('input[name=name]', "Beautiful relaxing space") 
    page.fill('input[name=description]', "A nice big relaxing space to vibe") 
    page.fill('input[name=price_per_night]', "75")
    page.fill('input[name=available_from]', "2026-03-22")
    page.fill('input[name=available_until]', "2026-03-28")
    page.click('text=List space') 
    
    # List new space
    page.goto(f"http://{test_web_address}/")
    page.click("text=My Spaces")
    page.click("text=Beautiful relaxing space")
    page.click("text=Edit")
    page.fill('input[name=name]', "Beautiful relaxing space edited") 
    page.fill('input[name=description]', "A nice big relaxing space to vibe edited") 
    page.fill('input[name=price_per_night]', "76")
    page.fill('input[name=available_from]', "2026-03-23")
    page.fill('input[name=available_until]', "2026-03-29")
    page.click('text=Update space') 
    page.click("text=Beautiful relaxing space edited") 
    spaces_tag = page.locator(".t-space-container")
    expect(spaces_tag).to_have_text(
        "Beautiful relaxing space edited\n"
        "A nice big relaxing space to vibe edited\n"
        "£76.00 per night\n"
        "Available from: 2026-03-23 until 2026-03-29"
    )