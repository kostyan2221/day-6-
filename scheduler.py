import schedule
import time
from config import CHECK_INTERVAL_MINUTES

class PriceScheduler:
    def __init__(self, job):
        self.job = job

    def start(self):
        schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(self.job)
        while True:
            schedule.run_pending()
            time.sleep(1)
