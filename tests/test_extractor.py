from extractor import HtmlExtractor

HTML = '<div class="product-card"><span class="title">Test Product</span><span class="price">1 299 ₽</span></div>'

def test_extract_ok():
    r = HtmlExtractor().extract(HTML, ".product-card")
    assert r["title"] == "Test Product" and "1 299" in r["price_raw"]

def test_extract_missing():
    assert HtmlExtractor().extract("<div></div>", ".product-card") is None
