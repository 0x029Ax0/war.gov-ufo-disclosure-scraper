from pathlib import Path
from urllib.parse import urlparse
from camoufox.sync_api import Camoufox


BASE_URL = "https://www.war.gov/UFO/"


def scrape_ufo_files(context, page):
    # Go to the war.gov website
    print(f"Going to {BASE_URL}")
    page.goto(BASE_URL)

    # Pagination loop
    running = True
    while running:

        # List all currently visible documents
        document_list = page.query_selector_all("#recordList .record-row")
        print(f"Found {str(len(document_list))} documents")

        # Loop through them
        for _, item in enumerate(document_list):

            # Read some details
            title = item.query_selector(".record-title").inner_text()
            agency = item.query_selector_all(".record-meta")[0].inner_text()
            print(f"- {title} [{agency}]")

            # Click the row to open the modal
            item.click()
            print(f"- opening document details modal")

            # Click the download button
            download_button = page.query_selector(".record-modal-download")
            with context.expect_page() as page_info:
                download_button.click()
            print(f"- clicked the download button")

            # Wait for the new tab to finish loading
            new_tab = page_info.value
            new_tab.wait_for_load_state("load")
            print(f"- new tab finished loading")

            # Grab the PDF url
            pdf_url = new_tab.url
            print(f"- pdf url: {pdf_url}")

            # Download the PDF
            filename = Path(urlparse(pdf_url).path).name  # e.g. "report-2024.pdf"
            output_path = Path("downloads") / filename
            output_path.parent.mkdir(parents=True, exist_ok=True)
            response = context.request.get(pdf_url, headers={"Referer": page.url})
            output_path.write_bytes(response.body())
            print(f"- saved to {output_path}")

            # Close the modal
            close_button = page.query_selector(".record-modal-close")
            close_button.click()
            print(f"- closed the modal")

        # Find the next link
        next_button = page.query_selector("button.pagination-next")
        next_button_is_disabled = next_button.is_disabled()
        if next_button_is_disabled:
            running = False
            print(f"Reached last page")
        else:
            next_button.click()
            print(f"Opened next page")


if __name__ == "__main__":
    print("\n Scraping war.gov's UFO disclosure documents\n")
    launch_options = {"headless": True}
    with Camoufox(**launch_options) as browser:
        context = browser.new_context()
        page = context.new_page()
        scrape_ufo_files(context, page)
    print("Finished!")