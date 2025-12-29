from urllib.parse import urljoin

BASE = "http://www.guiadosquadrinhos.com"

def normalize_comic_url(href):
    """
    Corrige URLs quebradas do Guia dos Quadrinhos
    """
    if not href:
        return None

    href = href.strip()

    # Remove barras erradas antes de ponto
    href = href.replace("/.", "/")

    # Corrige casos tipo "-1/.h049100"
    href = href.replace("/.h", "/h")

    return urljoin(BASE, href)
