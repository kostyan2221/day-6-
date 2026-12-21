from fetcher import HttpFetcher
from extractor import HtmlExtractor
from normalizer import DataNormalizer
from repository import PriceRepository
from notifier import AlertNotifier
from scheduler import PriceScheduler
from config import DB_PATH

TARGETS = [
    {"url": "https://example.com/product/1", "selector": ".product-card"},
]

def run_check():
    fetcher, extractor = HttpFetcher(), HtmlExtractor()
    normalizer, repo, notifier = DataNormalizer(), PriceRepository(DB_PATH), AlertNotifier()
    for t in TARGETS:
        html = fetcher.fetch(t["url"])
        if not html:
            continue
        data = extractor.extract(html, t["selector"])
        if not data:
            continue
        price = normalizer.normalize_price(data["price_raw"])
        if price is None:
            continue
        repo.add_product(t["url"], data["title"])
        repo.save_price(t["url"], price)
        notifier.notify(f"{data['title']}: {price}")

if __name__ == "__main__":
    run_check()
    PriceScheduler(run_check).start()
