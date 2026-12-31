import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
HEADERS = {
    # A standard browser User-Agent helps avoid basic bot blocks.
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}
TIMEOUT_SECONDS = 15
MAX_HEADLINES = 5


def fetch_html(url: str) -> str:
    """Fetch HTML after verifying a successful HTTP status code."""
    response = requests.get(url, headers=HEADERS, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()  # Raises HTTPError on 4xx/5xx responses.
    return response.text


def extract_unique_headlines(html: str, limit: int = MAX_HEADLINES) -> list[str]:
    """Parse HTML and return up to `limit` non-empty, deduplicated headlines."""
    soup = BeautifulSoup(html, "html.parser")

    # Prefer headings inside <main> first; fall back to document-wide <h2>/<h3>.
    candidates = soup.select("main h2, main h3")
    if not candidates:
        candidates = soup.select("h2, h3")

    headlines: list[str] = []
    seen: set[str] = set()

    for tag in candidates:
        text = " ".join(tag.get_text(" ", strip=True).split())
        if not text:
            continue
        key = text.casefold()
        if key in seen:
            continue
        seen.add(key)
        headlines.append(text)
        if len(headlines) >= limit:
            break

    return headlines


def main() -> None:
    try:
        html = fetch_html(URL)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return

    headlines = extract_unique_headlines(html, limit=MAX_HEADLINES)

    if not headlines:
        print("No headlines found (page may use dynamic JS or changed markup).")
        return

    # Prints 1. ... up to N. (handles fewer than 5 safely).
    for index, headline in enumerate(headlines, start=1):
        print(f"{index}. {headline}")


if __name__ == "__main__":
    main()
