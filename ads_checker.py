def check_ads_txt(ads_txt_content, seller_domain="purplepatch.com"):
    lines = ads_txt_content.splitlines()
    entries = [line.strip() for line in lines if seller_domain in line.lower()]
    return {
        "found": bool(entries),
        "entries": entries
    }
