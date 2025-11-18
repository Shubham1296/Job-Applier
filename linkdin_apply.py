from playwright.sync_api import sync_playwright
import time

def login_linkdin(page):
    page.goto("https://www.linkedin.com/login")
    user_input = page.locator('input[id="username"]')
    user_input.click()
    user_input.fill("wiz99998888@gmail.com")
    user_password = page.locator('input[id="password"]')
    user_password.click()
    user_password.fill("Singh@2907")
    # page.keyboard.press("Enter")
    signin_button = page.locator('.btn__primary--large')
    signin_button.click()
    print("logged in successfully")

def search_for_role(page):
    time.sleep(10)
    page.goto("https://www.linkedin.com/jobs/search-results/?eBP=NOT_ELIGIBLE_FOR_CHARGING&f_AL=true&f_EA=true&keywords=SDET")
    time.sleep(10)

def start_applying(page):
    jobs = True
    jobs = page.locator(".job-card-job-posting-card-wrapper")
    print("this is the number of jobs: ", jobs.count())
    for i in range(jobs.count()):
        try:
            jobs.nth(i).click()
            apply_button = page.locator('button:has-text("Easy Apply")')
            if apply_button.count() > 0:
                apply_button.nth(0).click()
                print("apply button clicked")
                time.sleep(3)

           
        except:
            jobs.nth(i).click()
            

        time.sleep(3)

        try:
            apply_button = target_page.locator('button:has-text("Easy Apply")')
            if apply_button.count() > 0:
                apply_button.nth(0).click()
                print("apply button clicked")
                time.sleep(3)
                submit_button = target_page.locator('button:has-text("Submit application")')
                if submit_button.count() > 0:
                    submit_button.nth(0).click()
                    print("application submitted")
                else:
                    print("No submit button found, possibly multi-step application")
                    discard_button = target_page.locator('button:has-text("Discard")')
                    if discard_button.count() > 0:
                        discard_button.nth(0).click()
                        time.sleep(1)
                        confirm_discard = target_page.locator('button:has-text("Discard")')
                        if confirm_discard.count() > 0:
                            confirm_discard.nth(0).click()
                            print("discarded the multi-step application")
            else:
                print("No easy apply button found")
        except Exception as e:
            print("Error while applying:", e)

        if target_page != page:
            target_page.close()
        else:
            target_page.go_back()
            time.sleep(2)


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    login_linkdin(page)
    search_for_role(page) 
    start_applying(page)  
    time.sleep(5)
    browser.close()