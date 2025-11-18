# app/scripts/naukri_apply.py
from playwright.sync_api import sync_playwright
from ..utils import save_applied_job
from ..database import SessionLocal
import time
import requests
from ..config import settings

total_pages = 10
page_num = 1

def login_naukri(page):
    page.goto('https://www.naukri.com/nlogin/login')
    page.click('#usernameField')
    page.fill('#usernameField', settings.naukri_username)
    page.click('#passwordField') 
    page.fill('#passwordField', settings.naukri_password)
    login_buttons = page.locator("button[type=submit]", has_text="Login")
    login_buttons.nth(0).click()

API_URL = "https://llama4.llama-shubham.workers.dev/"

def get_api_answer(question: str, options: list[str]) -> list[str]:
    print("Api call initiated")
    resp = requests.post(
        API_URL,
        json={"question": question, "options": options},
        headers={"Content-Type": "application/json"}
    )
    print("Api call completed")

    data = resp.json()
    print("this is the response from api: ", data)

    # Always return a list
    if isinstance(data, list):
        return data
    else:
        return [str(data)]

def answer_checkbox(page, question: str):
    print("Answering the checkboxes now>>>")
    #n collect all available options
    checkboxes = page.locator("input.mcc__checkbox")
    labels = page.locator("label.mcc__label")
    options = [labels.nth(i).inner_text().strip() for i in range(checkboxes.count())]


    print("sending this question and options to the api: ")
    print(question)
    print(options)

    selected_values = get_api_answer(question, options)
    for i in range(checkboxes.count()):
        label_text = labels.nth(i).inner_text().strip()
        print(label_text)
        if label_text in selected_values:
            print("this is the selected value: ", label_text, checkboxes.nth(i))
            labels.nth(i).click()

    page.locator("div.sendMsg", has_text="Save").click()

def answer_radio(page, question: str):
    print("Answering the radio buttons now>>>")
    radios = page.locator("input.ssrc__radio")
    labels = page.locator("label.ssrc__label")
    options = [labels.nth(i).inner_text().strip() for i in range(radios.count())]
    print("sending this question and options to the api: ")
    print(question)
    print(options)

    selected_values = get_api_answer(question, options)
    # API returns first/only answer for radio
    selected_value = selected_values[0]
    for i in range(radios.count()):
        if labels.nth(i).inner_text().strip() == selected_value:
            print("this is the selected value: ", selected_value, radios.nth(i))
            labels.nth(i).click()
            break
    page.locator("div.sendMsg", has_text="Save").click()

def answer_input(page, question: str):
    # ask API with no options
    print("Answering the input now>>>")
    print("sending this question to the api: ")
    print(question)

    selected_values = get_api_answer(question, [])
    answer_text = ', '.join(map(str, selected_values)) 
    print("this is the text answer", answer_text)
    input_box = page.locator(".chatbot_InputContainer")
    time.sleep(3)
    input_box.type(answer_text)
    print("input bix filled")
    page.locator("div.sendMsg", has_text="Save").click()

def answer_chatbot_questions(page):
    """Loop through chatbot questions and answer them until no more appear."""
    # wait for chatbot container to appear
    time.sleep(5)
    print("answering the questions now ...")

    answered_questions = set()

    while True:
        # get the last bot question text
        bot_spans = page.locator(".botMsg span")
        print("answering this question now: ", bot_spans)
        if bot_spans.count() == 0:
            break
        last_question = bot_spans.nth(bot_spans.count() - 1).inner_text().strip()

        print("this is the current question:")
        print(last_question)

        answered_questions.add(last_question)

        # Detect input type
        if page.locator("input.mcc__checkbox").count() > 0:
            print("checkboxes found")
            answer_checkbox(page, last_question)

        elif page.locator("input.ssrc__radio").count() > 0:
            print("radio buttons found")
            answer_radio(page, last_question)

        elif page.locator("div.textArea[contenteditable='true']").count() > 0:
            print("text input found")
            answer_input(page, last_question)

        else:
            print("No recognizable input for question:", last_question)
            break

        time.sleep(3)  # wait for next question to load

def search_for_desired_role(page):
    print("searching for desired role")
    search_bar = page.locator(".nI-gNb-sb__main")
    search_bar.click()
    time.sleep(2)
    expanded_search_bar = page.locator(".nI-gNb-sb__keywords")
    expanded_search_bar.click()
    expanded_search_bar.type("Django developer")
    search_button = page.locator(".ni-gnb-icn-search")
    search_button.click()
    time.sleep(5)

def apply_filter(page):
    print("applying filter")
    filter_dropdown = page.locator("#filter-sort")
    filter_dropdown.click()
    time.sleep(1)
    date_button = page.locator('li.styles_ss__menu-item__T4rgB[title="Date"]')
    date_button.click()
    time.sleep(5)

def start_applying(page,db):
    all_jobs = page.locator(".srp-jobtuple-wrapper")
    count = all_jobs.count()
    print("this is the number of jobs found: ", count)

    for i in range(count):
        # Try to open job in new tab
        try:
            with page.context.expect_page(timeout=3000) as new_page_info:
                all_jobs.nth(i).click()
            target_page = new_page_info.value
            print("Job opened in a new tab")
        except:
            all_jobs.nth(i).click()
            target_page = page
            print("Job opened in same tab")

        time.sleep(3)

        # Wait for apply button
        try:    
                role = target_page.locator("h1.styles_jd-header-title__rZwM1")
                company_name = target_page.locator("div.styles_jd-header-comp-name__MvqAI a").inner_text().strip()
                print(f"applying for {role} in {company_name}")
                save_applied_job(db, company_name=company_name, role=role)

                apply_buttons = target_page.locator('#apply-button')
                if apply_buttons.count() > 0:
                    apply_buttons.nth(0).click()
                else:
                    print("No apply button found")
                time.sleep(3)
                try:
                    chatbot = target_page.locator(".chatbot_Drawer")
                    print("chatbot found", chatbot)
                    if chatbot:
                        time.sleep(1)
                        print("chatbot found initiateing answer question function")
                        answer_chatbot_questions(target_page)
                except:
                    print("chatbot not found")
        except Exception as e:
            print("Error while applying:", e)

        if target_page != page:
            target_page.close()
        else:
            target_page.go_back()
            time.sleep(2)


def run_naukri_script():
    db = SessionLocal()
    with sync_playwright() as play:
        browser  = play.chromium.launch(headless=True)  # headless inside Docker
        page = browser.new_page()
        login_naukri(page)
        time.sleep(5)
        search_for_desired_role(page)
        time.sleep(5)
        start_applying(page, db)  # pass db to start_applying
        for i in range(total_pages-1):
            page.locator('a:has-text("Next")').click()
            print("this is the page number: ", page_num)
            start_applying(page,db)
            page_num += 1
            time.sleep(2)
            page.locator("a.fleft", has_text="Next").click()
            time.sleep(5)
    db.close()


