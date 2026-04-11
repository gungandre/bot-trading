import yfinance as yf
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class DataIngestor:
    def __init__(self, tickers):
        self.tickers = tickers

    def fetch_data(self, period="6mo", interval="1d"):
        """
        Fetches historical data for configured tickers.
        """
        data_store = {}
        for ticker in self.tickers:
            try:
                logger.info(f"Fetching data for {ticker}...")
                stock = yf.Ticker(ticker)
                # Fetch more history if needed for long-period indicators (like SMA 50)
                df = stock.history(period=period, interval=interval)
                
                if df.empty:
                    logger.warning(f"No data found for {ticker}")
                    continue
                
                # Standardize columns
                df.columns = [col.lower() for col in df.columns]
                data_store[ticker] = df
                
            except Exception as e:
                logger.error(f"Error fetching data for {ticker}: {e}")
        
        return data_store
