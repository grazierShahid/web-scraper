import os
from slot_finder import extract_ad_slots
from viewability import analyze_viewability

BASE_PATH = os.path.dirname(os.path.abspath(__file__))

def get_competitors_from_ads_txt(own_seller_id="purplepatch.com"):
    competitors = []
    ads_folder = os.path.join(BASE_PATH, "Ads.Txt")
    for filename in os.listdir(ads_folder):
        if filename.endswith(".txt"):
            full_path = os.path.join(ads_folder, filename)
            with open(full_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            for line in lines:
                line = line.strip()
                if not line or line.startswith("#") or own_seller_id in line.lower():
                    continue
                parts = [p.strip() for p in line.split(",")]
                if len(parts) >= 3:
                    domain, seller_id, relationship = parts[:3]
                    competitors.append({
                        "domain": domain,
                        "seller_id": seller_id,
                        "relationship": relationship
                    })
    return competitors


def get_competitor_slots(competitors, own_publisher_id="53126d71827fcba70ff68055b9a73ca1pdt"): # hard coded purplepatch id as default owner
    competitor_slots = []

    # instead of scraping, i am using sample file for simplicity and time saving purpose
    # i used httpx for scrap in previous tasks
    adslot_folder = os.path.join(BASE_PATH, "Adslot code")
    for filename in os.listdir(adslot_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(adslot_folder, filename)
            with open(file_path, "r", encoding="utf-8") as f:
                html_content = f.read()

            # extract all slots
            slots = extract_ad_slots(html_content)

            # filter out own slots
            for slot in slots:
                if slot.get("slot_id") != own_publisher_id:
                    competitor_slots.append(slot)

    # analyze viewability
    competitor_slots = analyze_viewability(competitor_slots)
    return competitor_slots
