def analyze_viewability(ad_slots):
    analyzed_slots = []

    for slot in ad_slots:
        viewability = "Low" # assume as default

        position = slot.get("position", "").lower()
        adtype = slot.get("adtype", "").lower()
        width = int(slot.get("width") or 0)
        height = int(slot.get("height") or 0)

        if adtype != "banner":
            # if banner, it is scrollable and not noticeable. so take it as low
            viewability = "Low"
        else:
            # in the given sample, all position is set as `static`. i use sticky, dynamic, floating as HTML view
            if position in ["static", "sticky"]:
                # use ad size to refine
                if width >= 300 and height >= 250:
                    viewability = "High"
                else:
                    viewability = "Medium"
            elif position in ["dynamic", "floating"]:
                viewability = "Medium"
            else:
                viewability = "Low"

        slot_with_view = slot.copy()
        slot_with_view["viewability"] = viewability
        analyzed_slots.append(slot_with_view)

    return analyzed_slots
