import time
from dataclasses import dataclass
from urllib.parse import urlparse
import httpx
from bs4 import BeautifulSoup


@dataclass
class PageFacts:
    url: str
    status_code: int
    load_time_ms: int
    title: str
    meta_description: str
    h1_tags: list[str]
    word_count: int
    images_without_alt: int
    cta_texts: list[str]
    excerpt: str


def collect_page_facts(url: str, timeout_s: float = 12.0) -> PageFacts:
    start = time.perf_counter()
    headers = {"User-Agent": "RoastBot/1.0 (+audit-check)"}

    with httpx.Client(follow_redirects=True, timeout=timeout_s, headers=headers) as client:
        resp = client.get(url)
        resp.raise_for_status()

    elapsed_ms = int((time.perf_counter() - start) * 1000)
    soup = BeautifulSoup(resp.text, "html.parser")

    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()

    title = (soup.title.string or "").strip() if soup.title and soup.title.string else ""
    meta_tag = soup.find("meta", attrs={"name": lambda v: v and v.lower() == "description"})
    meta_desc = (meta_tag.get("content") or "").strip() if meta_tag else ""

    h1_tags = [h.get_text(" ", strip=True) for h in soup.find_all("h1") if h.get_text(" ", strip=True)]
    images = soup.find_all("img")
    missing_alt = sum(1 for img in images if not (img.get("alt") or "").strip())

    ctas = []
    for el in soup.find_all(["a", "button"]):
        txt = el.get_text(" ", strip=True)
        if txt and len(txt) <= 50:
            ctas.append(txt)
    ctas = list(dict.fromkeys(ctas))[:10]

    body_text = " ".join(soup.get_text(" ", strip=True).split())
    words = body_text.split()

    parsed_host = urlparse(str(resp.url)).netloc or url
    return PageFacts(
        url=str(resp.url),
        status_code=resp.status_code,
        load_time_ms=elapsed_ms,
        title=title or f"(missing title on {parsed_host})",
        meta_description=meta_desc,
        h1_tags=h1_tags[:5],
        word_count=len(words),
        images_without_alt=missing_alt,
        cta_texts=ctas,
        excerpt=" ".join(words[:350]),
    )