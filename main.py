import time
from crawler.session import create_session
from crawler.list_pages import get_list_page, extract_links
from crawler.aspnet import get_next_page_payload
from crawler.comic_page import scrape_comic
from database.db import Session
from database.models import Comic

session = create_session()
db = Session()

soup = get_list_page(session)
page = 1

while True:
    print(f"\n📄 Página {page}")

    links = extract_links(soup)
    print(f"{len(links)} gibis encontrados")

    for link in links:
        if db.query(Comic).filter_by(url=link).first():
            print("⏭️ já existe:", link)
            continue

        data = scrape_comic(session, link)
        if not data:
            continue

        comic = Comic(
            titulo=data["titulo"],
            url=data["url"],
            editora=data["editora"],
            numero=data["numero"],
            ano=data["ano"],
            capa_url=data["capa_url"]
        )


        db.add(comic)
        db.commit()

        print("✅ salvo:", data["titulo"])
        time.sleep(1)

    payload = get_next_page_payload(soup)
    if not payload:
        print("🏁 fim")
        break

    time.sleep(2)
    soup = get_list_page(session, payload)
    page += 1
