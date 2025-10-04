from bs4 import BeautifulSoup

def extract_ad_slots(html_content):
    soup = BeautifulSoup(html_content, "lxml")
    ad_slots = []

    for ins_tag in soup.find_all("ins"):
        if ins_tag.get("data-purplepatch-slotid"):
            slot = {
                "slot_id": ins_tag.get("data-purplepatch-slotid"),
                "publisher_name": ins_tag.get("data-publisher-name"),
                "publisher_url": ins_tag.get("data-publisher-url"),
                "adtype": ins_tag.get("data-publisher-adtype"),
                "category": ins_tag.get("data-publisher-category"),
                "position": ins_tag.get("data-publisher-position"),
                "slot_number": ins_tag.get("data-publisher-slot"),
                "width": ins_tag.get("data-publisher-width"),
                "height": ins_tag.get("data-publisher-height"),
            }
            ad_slots.append(slot)

    return ad_slots
