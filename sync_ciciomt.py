import os
from pathlib import Path

from playwright.sync_api import sync_playwright
from pydrive2.auth import GoogleAuth
from pydrive2.drive import GoogleDrive


FOLDER_ID = "1N-yFw4KXW7vzfGS-PuZWldUoY9OTUwhT"

DOWNLOAD_DIR = "temp_downloads"

PAGE_URL = (
    "https://cicresearch.ca/IOTDataset/CICIoMT2024/"
    "browse.php?p=WiFI_and_MQTT%2Fattacks%2FCSV%2Ftrain"
)


Path(DOWNLOAD_DIR).mkdir(exist_ok=True)

gauth = GoogleAuth()

try:
    gauth.LoadCredentialsFile("credentials.json")
except:
    pass

if gauth.credentials is None:
    print("Authenticating with Google...")
    gauth.LocalWebserverAuth()

elif gauth.access_token_expired:
    print("Refreshing token...")
    gauth.Refresh()

else:
    gauth.Authorize()

gauth.SaveCredentialsFile("credentials.json")

drive = GoogleDrive(gauth)

print("Connected to Google Drive")



print("Checking existing Drive files...")

existing_files = set()

try:
    file_list = drive.ListFile({
        "q": f"'{FOLDER_ID}' in parents and trashed=false"
    }).GetList()

    existing_files = {f["title"] for f in file_list}

    print(f"Found {len(existing_files)} existing files")

except Exception as e:
    print("Could not read Drive folder:", e)



with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    context = browser.new_context(
        storage_state="state.json",
        accept_downloads=True
    )

    page = context.new_page()

    print("Opening CICIoMT page...")

    page.goto(PAGE_URL)

    page.wait_for_load_state("networkidle")

    links = page.locator("a")

    count = links.count()

    print(f"Found {count} links")

    for i in range(count):

        link = links.nth(i)

        href = link.get_attribute("href")

        if not href:
            continue

        if "download.php?file=" not in href:
            continue

        filename = href.split("%2F")[-1]


        if filename in existing_files:
            print(f"Skipping existing file: {filename}")
            continue

        print(f"\nDownloading: {filename}")

        try:

            with page.expect_download() as download_info:
                link.click()

            download = download_info.value

            file_path = os.path.join(
                DOWNLOAD_DIR,
                download.suggested_filename
            )

            download.save_as(file_path)

            print("Uploading to Drive...")

            gfile = drive.CreateFile({
                "title": download.suggested_filename,
                "parents": [{"id": FOLDER_ID}]
            })

            gfile.SetContentFile(file_path)
            gfile.Upload()

            print("Uploaded!")

            existing_files.add(download.suggested_filename)

            os.remove(file_path)

            print("Deleted local copy")

        except Exception as e:
            print(f"Failed on {filename}")
            print(e)

    browser.close()

print("\nAll done!")