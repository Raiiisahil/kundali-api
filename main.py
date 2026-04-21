from fastapi import FastAPI
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/kundali")
def get_kundali(dob: str, tob: str, pob: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Open DrikPanchang Kundali page
        page.goto("https://www.drikpanchang.com/jyotisha/kundali/")

        # Fill inputs
        page.fill('input[name="date"]', dob)
        page.fill('input[name="time"]', tob)
        page.fill('input[name="place"]', pob)

        # Click submit (you may need to adjust selector)
        page.click('input[type="submit"]')

        page.wait_for_timeout(5000)

        # Extract some data (example)
        content = page.content()

        browser.close()

        return {
            "raw_html": content[:1000]  # just preview for now
        }
