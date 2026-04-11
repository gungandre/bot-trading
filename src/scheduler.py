from apscheduler.schedulers.blocking import BlockingScheduler
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class MarketScheduler:
    def __init__(self, job_func, config):
        self.scheduler = BlockingScheduler()
        self.job_func = job_func
        self.config = config

    def is_market_open(self):
        """
        Checks if current time is within IDX market hours (WIB).
        """
        now = datetime.now().time()
        day = datetime.now().weekday() # 0 = Monday, 6 = Sunday

        if day >= 5: # Weekend
            return False

        s1_start = datetime.strptime(f"{self.config.MARKET_SESSION_1[0]}:{self.config.MARKET_SESSION_1[1]}", "%H:%M").time()
        s1_end = datetime.strptime(f"{self.config.MARKET_SESSION_1[1]}:00", "%H:%M").time() # This logic is slightly off in config, but let's fix here
        
        # Simplified market check (09:00 - 16:00)
        start_time = datetime.now().replace(hour=9, minute=0, second=0).time()
        end_time = datetime.now().replace(hour=16, minute=0, second=0).time()
        
        return start_time <= now <= end_time

    def run_job(self):
        if self.is_market_open():
            logger.info("Market is OPEN. Running analysis...")
            self.job_func()
        else:
            logger.info("Market is CLOSED. Skipping analysis.")

    def start(self, interval_minutes=15):
        logger.info(f"Starting scheduler every {interval_minutes} minutes...")
        # run_job will be called immediately because of next_run_time
        self.scheduler.add_job(
            self.run_job, 
            'interval', 
            minutes=interval_minutes, 
            next_run_time=datetime.now()
        )
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            pass
