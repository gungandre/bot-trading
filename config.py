import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    TICKERS = os.getenv("TICKERS", "BBCA.JK,TLKM.JK,ASII.JK").split(",")
    SIGNALS_FILE = os.getenv("SIGNALS_FILE", "signals.txt")
    
    # Strategy parameters
    RSI_PERIOD = int(os.getenv("RSI_PERIOD", 14))
    SMA_SHORT = int(os.getenv("SMA_SHORT", 20))
    SMA_LONG = int(os.getenv("SMA_LONG", 50))
    
    # AI Advisor (Ollama / Gemma 4)
    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma4")
    OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", 60))
    
    # Market Hours (WIB)
    # Session 1: 09:00 - 12:00
    # Session 2: 13:30 - 16:00
    MARKET_SESSION_1 = (9, 12, 0)
    MARKET_SESSION_2 = (13, 16, 0)
