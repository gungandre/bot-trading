import pandas as pd
import logging

logger = logging.getLogger(__name__)

class StrategyEngine:
    def __init__(self, rsi_period=14, sma_short=20, sma_long=50):
        self.rsi_period = rsi_period
        self.sma_short = sma_short
        self.sma_long = sma_long

    def calculate_indicators(self, df):
        """
        Calculates SMA and RSI manually using Pandas.
        """
        # SMA
        df[f"SMA_{self.sma_short}"] = df['close'].rolling(window=self.sma_short).mean()
        df[f"SMA_{self.sma_long}"] = df['close'].rolling(window=self.sma_long).mean()

        # RSI
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=self.rsi_period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.rsi_period).mean()
        
        # Avoid division by zero
        rs = gain / loss
        df[f"RSI_{self.rsi_period}"] = 100 - (100 / (1 + rs))
        
        return df

    def analyze(self, ticker, df):
        """
        Calculates indicators and generates signals.
        Returns a dictionary with signal data.
        """
        if df.empty or len(df) < self.sma_long:
            logger.warning(f"Not enough data for {ticker} to calculate indicators.")
            return None

        # Calculate Indicators
        df = self.calculate_indicators(df)

        rsi_col = f"RSI_{self.rsi_period}"
        sma_s_col = f"SMA_{self.sma_short}"
        sma_l_col = f"SMA_{self.sma_long}"

        # Get latest values
        latest = df.iloc[-1]
        prev = df.iloc[-2]

        rsi_val = latest[rsi_col]
        sma_s_val = latest[sma_s_col]
        sma_l_val = latest[sma_l_col]
        
        close_price = latest['close']

        signal = "HOLD"
        reason = ""

        # Logic: Simple Golden Cross and RSI
        # Buy: SMA Short crosses above SMA Long OR RSI is oversold
        if prev[sma_s_col] <= prev[sma_l_col] and sma_s_val > sma_l_val:
            signal = "BUY"
            reason = "Golden Cross (SMA20/50)"
        elif rsi_val < 30:
            signal = "BUY"
            reason = "RSI Oversold (<30)"
        
        # Sell: SMA Short crosses below SMA Long OR RSI is overbought
        elif prev[sma_s_col] >= prev[sma_l_col] and sma_s_val < sma_l_val:
            signal = "SELL"
            reason = "Death Cross (SMA20/50)"
        elif rsi_val > 70:
            signal = "SELL"
            reason = "RSI Overbought (>70)"

        return {
            "ticker": ticker,
            "price": round(close_price, 2),
            "rsi": round(rsi_val, 2) if not pd.isna(rsi_val) else 0.0,
            "sma_short": round(sma_s_val, 2) if not pd.isna(sma_s_val) else 0.0,
            "sma_long": round(sma_l_val, 2) if not pd.isna(sma_l_val) else 0.0,
            "signal": signal,
            "reason": reason
        }
