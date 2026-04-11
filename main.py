import argparse
import sys
import logging

# Set up logging FIRST before other imports
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

from config import Config
from src.data_ingestion import DataIngestor
from src.logic_engine import StrategyEngine
from src.notifier import Notifier
from src.scheduler import MarketScheduler

def trading_job():
    """
    The core process: Ingest -> Analyze -> Notify
    """
    logger.info("--- Starting Trading Analysis Cycle ---")
    
    # Initialize components
    ingestor = DataIngestor(Config.TICKERS)
    strategy = StrategyEngine(
        rsi_period=Config.RSI_PERIOD,
        sma_short=Config.SMA_SHORT,
        sma_long=Config.SMA_LONG
    )
    notifier = Notifier(Config.SIGNALS_FILE)
    
    # 1. Ingest
    data_store = ingestor.fetch_data()
    
    # 2. Analyze & Notify
    for ticker, df in data_store.items():
        result = strategy.analyze(ticker, df)
        if result:
            notifier.send_alert(result)
            
    logger.info("--- Analysis Cycle Completed ---")

def main():
    parser = argparse.ArgumentParser(description="IHSG Algorithmic Trading Bot")
    parser.add_argument("--now", action="store_true", help="Run the analysis once immediately")
    parser.add_argument("--schedule", action="store_true", help="Start the periodic scheduler")
    args = parser.parse_args()

    if args.now:
        logger.info("Executing immediate dry run...")
        trading_job()
    elif args.schedule:
        scheduler = MarketScheduler(trading_job, Config)
        # Start the scheduler (default every 15 mins)
        scheduler.start(interval_minutes=15)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
