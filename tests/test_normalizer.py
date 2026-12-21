from normalizer import DataNormalizer

def test_normalize_basic():
    n = DataNormalizer()
    assert n.normalize_price("12 500 ₽") == 12500.0
    assert n.normalize_price("1,299.99") == 1299.99
    assert n.normalize_price("нет в наличии") is None
