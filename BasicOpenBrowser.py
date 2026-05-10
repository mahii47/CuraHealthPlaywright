from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    
    browser = p.chromium.launch(headless=False,args=["--start-maximized"])

    page = browser.new_page(no_viewport=True)
    page.goto("https://katalon-demo-cura.herokuapp.com/")
    button = page.locator("#btn-make-appointment")
    button.click()

    username = page.locator("#txt-username")
    username.fill("John Doe")

    password = page.locator("#txt-password")
    password.fill("ThisIsNotAPassword")

    login = page.locator("#btn-login")
    login.click()


    input("Press Enter to close")
    



    