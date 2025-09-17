from playwright.sync_api import Page, expect  # type: ignore

"""
We can render the home page
"""

# def test_get_home_page(page, test_web_address):
#     page.goto(f"http://{test_web_address}/")

#     p_tag = page.locator("p").nth(0)

#     expect(p_tag).to_have_text("This is the homepage.")
