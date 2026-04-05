from playwright.sync_api import sync_playwright
import logging

def test_farmvest():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        test_farmvest.page = page



        logging.info("opening website")

        page.goto("https://farmvest.in/")

        page.screenshot(path="screenshots/page_loaded.png")


        logging.info("clicking on links")
        
        page.screenshot(path="screenshots/form_filled.png")


        page.get_by_role("link", name="Admin").click()
        page.get_by_role("link", name="Investor").click()
        page.get_by_role("link", name="Supervisor").click()
        page.get_by_role("link", name="Farm Manager").click()
        page.get_by_role("link", name="Doctor", exact=True).click()
        page.get_by_role("link", name="Asst. Doctor").click()
        page.get_by_role("navigation").get_by_role("link", name="Home").click()

        browser.close()
        

        



