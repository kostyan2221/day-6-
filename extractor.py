from bs4 import BeautifulSoup

class HtmlExtractor:
    def extract(self, html: str, selector: str):
        soup = BeautifulSoup(html, "lxml")
        node = soup.select_one(selector)
        if not node:
            return None
        title = node.select_one(".title")
        price = node.select_one(".price")
        if not title or not price:
            return None
        return {"title": title.get_text(strip=True), "price_raw": price.get_text(strip=True)}
