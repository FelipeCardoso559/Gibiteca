from bs4 import BeautifulSoup
from urllib.parse import urljoin
from crawler.aspnet import get_next_page_payload
from crawler.utils import normalize_comic_url

BASE = "http://www.guiadosquadrinhos.com"
LIST_URL = BASE + "/todas-capas-disponiveis"


def get_list_page(session, payload=None):
    if payload:
        r = session.post(LIST_URL, data=payload)
    else:
        r = session.get(LIST_URL)
    return BeautifulSoup(r.text, "html.parser")

def extract_links(soup):
    links = []
    for a in soup.select(".Lista_album_capas li a"):
        url = normalize_comic_url(a.get("href"))
        if url:
            links.append(url)
    return links
