import re

class DataNormalizer:
    def normalize_price(self, raw: str):
        cleaned = re.sub(r"[^\d.,]", "", raw)
        if "," in cleaned and "." in cleaned:
            cleaned = cleaned.replace(",", "")
        else:
            cleaned = cleaned.replace(",", ".")
        try:
            return float(cleaned)
        except ValueError:
            return None
