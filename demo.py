from extractor import HtmlExtractor
from normalizer import DataNormalizer
from repository import PriceRepository
from notifier import AlertNotifier

html = open("mock/sample.html", encoding="utf-8").read()
data = HtmlExtractor().extract(html, ".product-card")
print("1. Извлечено:", data)

price = DataNormalizer().normalize_price(data["price_raw"])
print("2. Нормализовано:", price)

repo = PriceRepository("demo.db")
repo.add_product("https://example.com/product/1", data["title"])
repo.save_price("https://example.com/product/1", price)

AlertNotifier().notify(f"{data['title']}: {price}")

repo.export_csv("https://example.com/product/1", "demo.csv")
print("3. CSV создан: demo.csv")
