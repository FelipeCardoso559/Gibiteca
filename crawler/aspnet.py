def get_aspnet_fields(soup):
    def val(id):
        tag = soup.find("input", {"id": id})
        return tag["value"] if tag else ""

    return {
        "__VIEWSTATE": val("__VIEWSTATE"),
        "__VIEWSTATEGENERATOR": val("__VIEWSTATEGENERATOR"),
        "__EVENTVALIDATION": val("__EVENTVALIDATION"),
    }


def get_next_page_payload(soup):
    pager = soup.find("div", id="MainContent_lstProfileView_dataPagerNumeric2")
    if not pager:
        return None

    next_btn = pager.find("a", string="»")
    if not next_btn:
        return None

    event_target = next_btn["href"].split("'")[1]

    data = get_aspnet_fields(soup)
    data["__EVENTTARGET"] = event_target
    data["__EVENTARGUMENT"] = ""
    return data
