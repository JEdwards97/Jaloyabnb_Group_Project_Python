from playwright.sync_api import Page, expect

    # ===============================================
    # Signup / User creation
    # ===============================================
def signup_user(page: Page, test_web_address: str, email="user@example.com"):
        """Helper to sign up a user and log in."""
        page.goto(f"http://{test_web_address}/signup")
        page.fill("input#name", "Test User")
        page.eval_on_selector("#dob", "el => el.value = '2000-10-10'")
        page.fill("input#phone", "01234567890")
        page.fill("input#email", email)
        page.fill("input#password", "password1@")
        page.click("button[type='submit']")
        page.wait_for_url(f"http://{test_web_address}/*")



    # ===============================================
    # List a new space successfully
    # ===============================================
def test_list_a_new_space_adds_new_space(page: Page, test_web_address, db_connection):
        db_connection.seed("seeds/jaloya_seed.sql")
        signup_user(page, test_web_address)

        # List new space
        page.goto(f"http://{test_web_address}/list-a-space")
        page.fill("input#name", "Beautiful relaxing space")
        page.fill("textarea#description", "A nice big relaxing space to vibe")
        page.fill("input#price_per_night", "75")
        page.eval_on_selector("#available_from", "el => el.value = '2026-03-22'")
        page.eval_on_selector("#available_until", "el => el.value = '2026-03-28'")
        page.fill("input#location", "Sheffield")

        page.click("button[type='submit']")
        page.wait_for_url(f"http://{test_web_address}/my-spaces/*")
        space_card = page.locator(".bg-white.rounded-2xl.shadow-md")  
        expect(space_card).to_contain_text("Beautiful relaxing space")
        expect(space_card).to_contain_text("A nice big relaxing space to vibe")
        expect(space_card).to_contain_text("Sheffield")
        expect(space_card).to_contain_text("£75.00")
        expect(space_card).to_contain_text("/ night")


    # ===============================================
    # Attempt to list a space with invalid dates
    # ===============================================
def test_list_a_new_space_with_valid_until_date_before_from(page: Page, test_web_address, db_connection):
        db_connection.seed("seeds/jaloya_seed.sql")
        signup_user(page, test_web_address)

        page.goto(f"http://{test_web_address}/list-a-space")
        page.fill("input#name", "Beautiful relaxing space")
        page.fill("textarea#description", "A nice big relaxing space to vibe")
        page.fill("input#price_per_night", "75")
        page.eval_on_selector("#available_from", "el => el.value = '2025-09-25'")
        page.eval_on_selector("#available_until", "el => el.value = '2025-09-22'")
        page.fill("input#location", "Sheffield")
        page.click("button[type='submit']")

        # Assert error message appears
        # error_locator = page.locator(".p-4.rounded-lg.bg-red-100.text-red-700")
        # expect(error_locator).to_have_text("'Available from' date cannot be after 'Available until' date.")
        expect(page.get_by_text("'Available from' date cannot be after 'Available until' date")).to_be_visible()


    # ===============================================
    # Edit an existing space
    # ===============================================
def test_edit_space_updated_db(page: Page, test_web_address, db_connection):
        db_connection.seed("seeds/jaloya_seed.sql")
        signup_user(page, test_web_address)

        # Create a space
        page.goto(f"http://{test_web_address}/list-a-space")
        page.fill("input#name", "Beautiful relaxing space")
        page.fill("textarea#description", "A nice big relaxing space to vibe")
        page.fill("input#price_per_night", "75")
        page.eval_on_selector("#available_from", "el => el.value = '2026-03-22'")
        page.eval_on_selector("#available_until", "el => el.value = '2026-03-28'")
        page.fill("input#location", "Sheffield")

        page.click("button[type='submit']")

        # Go to My Spaces
        page.goto(f"http://{test_web_address}/my-spaces/4")

        # Open the space management page
        space_card = page.locator("div", has_text="Beautiful relaxing space")
        space_card.locator("a", has_text="Manage Space").click()

        # Click "Edit Space" link
        page.locator("a", has_text="Edit Space").click()

        # Fill in new details
        page.fill('input[name=name]', "Beautiful relaxing space edited")
        page.fill('input[name=description]', "A nice big relaxing space to vibe edited")
        page.fill('input[name=price_per_night]', "76")

        # Submit the form
        page.locator("text=Update Space").click()

        # Back on My Spaces page, locate the updated card
        page.goto(f"http://{test_web_address}/my-spaces/4")
        space_card = page.locator(".bg-white.rounded-2xl.shadow-md")  # Tailwind card class
        expect(space_card).to_contain_text("Beautiful relaxing space edited")
        expect(space_card).to_contain_text("A nice big relaxing space to vibe edited")
        expect(space_card).to_contain_text("Sheffield")
        expect(space_card).to_contain_text("£76.00")