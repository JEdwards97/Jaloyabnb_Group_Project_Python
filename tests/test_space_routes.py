from playwright.sync_api import Page, expect
import pytest 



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

# ---------- My Spaces route ----------

def test_get_my_spaces_route(web_client):
    response = web_client.get('/my-spaces')
    assert response.status_code == 200 
    response.
# GET /my-spaces
# - should return 200
# - should render my-spaces.html
# - should display spaces returned by repository (mock SpaceRepository.all)

# ---------- List a space (GET) ----------
# GET /list-a-space
# - should return 200
# - should render list-a-space.html (look for form elements)

# ---------- List a space (POST success) ----------
# POST /list-a-space with valid data
# - should create a new space via repository.create
# - should redirect to /my-spaces

# ---------- List a space (POST validation failures) ----------
# POST with available_from date in the past
# - should flash "Dates cannot be in the past."
# - should re-render list-a-space.html

# POST with available_from > available_until
# - should flash "'Available from' date cannot be after 'Available until' date."
# - should re-render list-a-space.html

# POST with missing form fields
# - browser usually blocks this, but server-side should handle gracefully
# - should not crash and should re-render form with an error message

# ---------- View individual space ----------
# GET /my-spaces/<id>
# - should return 200
# - should render space-listing.html
# - should display the correct space details (mock SpaceRepository.find)

# ---------- Edge cases ----------
# GET /my-spaces/<id> with non-existent ID
# - should return 404 or show "not found" message (depending on design)

# POST /list-a-space


