import random
import time
import requests
from config import USER_AGENTS

class HttpFetcher:
    def __init__(self, timeout=15, max_retries=3):
        self.timeout = timeout
        self.max_retries = max_retries

    def fetch(self, url: str):
        headers = {"User-Agent": random.choice(USER_AGENTS)}
        for attempt in range(self.max_retries):
            try:
                resp = requests.get(url, headers=headers, timeout=self.timeout)
                if resp.status_code == 200:
                    return resp.text
                if resp.status_code in (403, 429, 500):
                    time.sleep(2 ** attempt)
                    continue
                return None
            except requests.RequestException:
                time.sleep(2 ** attempt)
        return None
