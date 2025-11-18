from playwright.sync_api import sync_playwright
import time
import requests
import random


API_URL = "https://llama4.llama-shubham.workers.dev/"
reccomended_jobs = True
applied_jobs = 0
def login_naukri(page):
    page.goto('https://www.naukri.com/nlogin/login')
    page.click('#usernameField')
    page.fill('#usernameField','wiz999888@gmail.com')
    page.click('#passwordField')
    page.fill('#passwordField','Singh@2907')
    login_buttons = page.locator("button[type=submit]", has_text="Login")
    login_buttons.nth(0).click()

def get_all_the_reccomended_jobs(page):
    page.goto('https://www.naukri.com/recommendedjobs')
    time.sleep(5)

    # Click the "You might like" tab
    # similar_jobs_tab = page.locator('#similar_jobs .tab-list-item')
    # similar_jobs_tab.click()
    # time.sleep(2)
    
    job_ckeckboxes = page.locator(".naukicon-ot-checkbox")
    count = job_ckeckboxes.count()
    if count == 0:
        global reccomended_jobs
        reccomended_jobs = False
        print("No more reccomended jobs available")
        return
    while count !=0: 
        print("this is the number of reccomended jobs: ", count)
        # Simulate hard refresh (Ctrl+Shift+R)
        page.goto('https://www.naukri.com/recommendedjobs', wait_until='load')
        page.reload(wait_until='load')  # Hard refresh
        time.sleep(5)
        # similar_jobs_tab = page.locator('#similar_jobs .tab-list-item'\\\
        # similar_jobs_tab.click()
        # time.sleep(2)
        for i in range(min(2,count)):
            i = random.randint(0, count-1)
            job_ckeckboxes.nth(i).click()
        apply_multiple_button = page.locator(".multi-apply-button")
        apply_multiple_button.click()
        time.sleep(5)
        try:
            chatbot = page.locator(".chatbot_Drawer")
            print("chatbot found", chatbot)
            if chatbot:
                time.sleep(1)
                print("chatbot found initiateing answer question function")
                answer_chatbot_questions(page)
            applied_jobs += 1
        except:
            print("chatbot not found")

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

with sync_playwright() as play:
    browser2  = play.chromium.launch(headless=False)
    page = browser2.new_page()
    login_naukri(page)
    time.sleep(4)
    for i in range(5):
        while reccomended_jobs:
            try:
                get_all_the_reccomended_jobs(page)
            except Exception as e:
                print("Error while applying:", e)
        input("Press Enter to exit...")
    browser2.close()