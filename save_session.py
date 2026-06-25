from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    context = browser.new_context()

    page = context.new_page()

    page.goto(
        "https://cicresearch.ca/IOTDataset/CICIoMT2024/browse.php?p=WiFI_and_MQTT%2Fattacks%2FCSV%2Ftrain"
    )

    print("\nLOGIN/REGISTER IF NEEDED")
    input("\nPress ENTER after the dataset page loads correctly...")

    context.storage_state(path="state.json")

    print("Session saved!")

    browser.close()