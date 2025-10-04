import os
import httpx
from bs4 import BeautifulSoup

from ads_checker import check_ads_txt
from slot_finder import extract_ad_slots
from viewability import analyze_viewability
from competitors import get_competitors_from_ads_txt, get_competitor_slots

BASE_PATH = os.path.dirname(os.path.abspath(__file__))

# load given example as scraping api response
def load_sample(file_path):
    full_path = os.path.join(BASE_PATH, file_path)
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()

# get all urls of the sitemap
def get_pages_from_sitemap(sitemap_url):
    response = httpx.get(sitemap_url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "xml")
    urls = [loc.text for loc in soup.find_all("loc")]
    return urls


def check_publisher():
    publisher_sitemap = "https://incrementx.com/sitemap.xml"

    # get list of pages from sitemap
    pages = get_pages_from_sitemap(publisher_sitemap)

    # store ads content
    ads_result = []

    # scrap each page of sitemap
    for url in pages:
        response = httpx.get(url, timeout=10)
        if response.status_code == 200:
            ads_result.append(check_ads_txt(response.text, "purplepatch.com"))

    # get from local Ads.Txt/ folder as sample
    ads_folder = os.path.join(BASE_PATH, "Ads.Txt")

    for filename in os.listdir(ads_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join("Ads.Txt", filename)
            ads_sample = load_sample(file_path)
            ads_result.append(check_ads_txt(ads_sample, "purplepatch.com"))

    print(f"{len(ads_result)} ads found for purplepatch\n")
    print(f"purplepatch seller information: {ads_result}\n")


def get_slot_and_position():
    slots_result = []

    # all url should be get from sitemap or write hardcoded link
    live_urls = ["https://adserver.purplepatch.online/async.js"]
    for url in live_urls:
        response = httpx.get(url, timeout=10)
        if response.status_code == 200:
            slots_result.extend(extract_ad_slots(response.text))

    # for sample, using local files
    adslot_folder = os.path.join(BASE_PATH, "Adslot code")
    for filename in os.listdir(adslot_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join("Adslot code", filename)
            html_content = load_sample(file_path)
            slots = extract_ad_slots(html_content)
            slots_result.extend(slots)

    print(f"Total {len(slots_result)} ad slots found:")
    for s in slots_result:
        print(f"Publisher: {s['publisher_name']}, AdType: {s['adtype']}, "
              f"Position: {s['position']}, Slot#: {s['slot_number']}, "
              f"Category: {s['category']}, Size: {s['width']}x{s['height']}")


def get_slot_viewability():
    slots_result = []

    # load all sample files from Adslot code. it should be get by http request
    adslot_folder = os.path.join(BASE_PATH, "Adslot code")
    for filename in os.listdir(adslot_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join("Adslot code", filename)
            html_content = load_sample(file_path)
            slots = extract_ad_slots(html_content)
            slots_result.extend(slots)

    # analyze viewability
    analyzed = analyze_viewability(slots_result)

    print(f"Viewability Analysis: ({len(analyzed)} ad slots):")
    for s in analyzed:
        print(f"Publisher: {s['publisher_name']}, Slot#: {s['slot_number']}, "
              f"Position: {s['position']}, Size: {s['width']}x{s['height']}, "
              f"Viewability: {s['viewability']}")


def get_competitor_analysis():
    # get competitors from Ads.Txt
    competitors = get_competitors_from_ads_txt()
    print(f"Total competitors found from Ads.Txt: {len(competitors)}\n")
    for c in competitors[:10]:  # print top 10 for preview
        print(f"Domain: {c['domain']}, SellerID: {c['seller_id']}, Relationship: {c['relationship']}")

    # find their ad slots and analyze viewability
    competitor_slots = get_competitor_slots(competitors)
    print(f"\nCompetitor ad slots ({len(competitor_slots)} total):")
    for s in competitor_slots:
        print(f"Publisher: {s['publisher_name']}, Slot#: {s['slot_number']}, "
              f"AdType: {s['adtype']}, Position: {s['position']}, "
              f"Size: {s['width']}x{s['height']}, Viewability: {s['viewability']}")


if __name__ == "__main__":
    # task-1: Check a publisher’s/ads.txt file and verify whether PurplePatch’s seller ID is included
    check_publisher()

    # task-2: Identify where our ad slots are placed on the publisher’s site and show their positions.
    get_slot_and_position()

    # task-3: Provide insights about slot viewability (a basic implementation or approach is acceptable).
    get_slot_viewability()

    # Task 4: Detect our competitors, their ad slots/positions, and viewability insights.
    get_competitor_analysis()