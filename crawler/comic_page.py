import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import requests

BASE = "http://www.guiadosquadrinhos.com"

def scrape_comic(session, url):
    r = session.get(url, timeout=15)

    if r.status_code == 404:
        print("⚠️ edição inexistente:", url)
        return None

    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    data = {
        "url": url,
        "titulo": None,
        "editora": None,
        "numero": None,
        "ano": None,
        "capa_url": None
    }

    # 🔹 TÍTULO + NÚMERO
    title_span = soup.find("span", id="nome_titulo_lb")
    if title_span:
        full_title = title_span.get_text(" ", strip=True)
        data["titulo"] = full_title

        # extrai número (n° 2, nº 10, n. 3 etc)
        m = re.search(r"n[º°\.]?\s*(\d+)", full_title, re.IGNORECASE)
        if m:
            data["numero"] = m.group(1)

    # 🔹 EDITORA
    editora = soup.find("a", id="editora_link")
    if editora:
        data["editora"] = editora.get_text(strip=True)

    # 🔹 ANO (de "setembro de 2024")
    data_publi = soup.find("span", id="data_publi")
    if data_publi:
        m = re.search(r"\b(19|20)\d{2}\b", data_publi.get_text())
        if m:
            data["ano"] = m.group(0)

    # 🔹 CAPA (OpenGraph)
    og = soup.find("meta", property="og:image")
    if og and og.get("content"):
        data["capa_url"] = urljoin(BASE, og["content"])

    return data