#!/usr/bin/env python3
"""
CLI Trading Bot Wrapper for OpenClaw Integration.

This script provides a command-line interface that OpenClaw can invoke
via shell commands to interact with the IHSG trading bot.

Usage:
    python cli_trading.py scan                 # Scan all tickers with AI analysis
    python cli_trading.py scan --no-ai         # Scan without AI analysis
    python cli_trading.py check BBCA.JK        # Check specific ticker
    python cli_trading.py portfolio            # Portfolio summary with AI
    python cli_trading.py status               # Show last scan results
    python cli_trading.py tickers              # List monitored tickers
    python cli_trading.py add GOTO.JK          # Add ticker to monitor
    python cli_trading.py remove GOTO.JK       # Remove ticker
"""

import argparse
import sys
import json
import os
import logging
from datetime import datetime

# Configure minimal logging to stderr so stdout stays clean for OpenClaw
logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger(__name__)

from config import Config
from src.data_ingestion import DataIngestor
from src.logic_engine import StrategyEngine
from src.ai_advisor import AIAdvisor

# Status file to persist last scan results
STATUS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "last_scan.json")


def get_all_signals(tickers=None):
    """
    Fetch data and analyze all tickers. Returns list of signal dicts.
    """
    target_tickers = tickers or Config.TICKERS
    ingestor = DataIngestor(target_tickers)
    strategy = StrategyEngine(
        rsi_period=Config.RSI_PERIOD,
        sma_short=Config.SMA_SHORT,
        sma_long=Config.SMA_LONG
    )

    data_store = ingestor.fetch_data()
    signals = []

    for ticker, df in data_store.items():
        result = strategy.analyze(ticker, df)
        if result:
            signals.append(result)

    return signals


def save_status(signals):
    """Save scan results to disk for later retrieval."""
    status = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "signals": signals
    }
    try:
        with open(STATUS_FILE, "w") as f:
            json.dump(status, f, indent=2)
    except Exception as e:
        logger.error(f"Failed to save status: {e}")


def load_status():
    """Load last scan results from disk."""
    try:
        if os.path.exists(STATUS_FILE):
            with open(STATUS_FILE, "r") as f:
                return json.load(f)
    except Exception as e:
        logger.error(f"Failed to load status: {e}")
    return None


def format_signal_text(signal_data):
    """Format a single signal for display."""
    ticker = signal_data.get("ticker", "N/A")
    price = signal_data.get("price", 0)
    rsi = signal_data.get("rsi", 0)
    sma_short = signal_data.get("sma_short", 0)
    sma_long = signal_data.get("sma_long", 0)
    signal = signal_data.get("signal", "HOLD")
    reason = signal_data.get("reason", "")

    emoji = "🟢" if signal == "BUY" else "🔴" if signal == "SELL" else "⚪"

    text = (
        f"📊 **{ticker}**\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"💰 Harga: Rp {price:,.0f}\n"
        f"📉 RSI (14): {rsi}\n"
        f"📈 SMA 20: Rp {sma_short:,.0f} | SMA 50: Rp {sma_long:,.0f}\n"
        f"{emoji} Sinyal: **{signal}**"
    )

    if reason:
        text += f"\n📌 Alasan: {reason}"

    return text


def cmd_scan(args):
    """Scan all tickers and optionally get AI analysis."""
    print("🔍 Memulai scan saham IHSG...\n")

    signals = get_all_signals()
    if not signals:
        print("❌ Gagal mengambil data. Cek koneksi internet.")
        return

    save_status(signals)

    # Print each signal
    for s in signals:
        print(format_signal_text(s))
        print()

    # AI Analysis
    if not args.no_ai:
        advisor = AIAdvisor()
        if advisor.is_available():
            print("🧠 **Analisis AI (Gemma 4)**\n")
            print("━━━━━━━━━━━━━━━━━━━━\n")
            ai_result = advisor.get_portfolio_analysis(signals)
            print(ai_result)
        else:
            print("⚠️ AI Advisor (Ollama) tidak tersedia. Menampilkan data teknikal saja.")
            print(f"ℹ️ Pastikan Ollama berjalan di {advisor.host}\n")

    # Summary
    buy_count = sum(1 for s in signals if s["signal"] == "BUY")
    sell_count = sum(1 for s in signals if s["signal"] == "SELL")
    hold_count = sum(1 for s in signals if s["signal"] == "HOLD")

    print(f"\n📋 **Ringkasan**: 🟢 BUY: {buy_count} | 🔴 SELL: {sell_count} | ⚪ HOLD: {hold_count}")
    print(f"🕐 Waktu scan: {datetime.now().strftime('%Y-%m-%d %H:%M:%S WIB')}")
    print(f"\n_⚠️ Disclaimer: Bukan saran investasi. Lakukan analisis mandiri (DYOR)._")


def cmd_check(args):
    """Check a specific ticker."""
    ticker = args.ticker.upper()
    if not ticker.endswith(".JK"):
        ticker += ".JK"

    print(f"🔍 Menganalisis {ticker}...\n")

    signals = get_all_signals(tickers=[ticker])
    if not signals:
        print(f"❌ Gagal mengambil data untuk {ticker}.")
        print("Pastikan kode saham benar dan ditambah .JK (contoh: BBCA.JK)")
        return

    signal_data = signals[0]
    print(format_signal_text(signal_data))
    print()

    # AI Analysis for single stock
    if not args.no_ai:
        advisor = AIAdvisor()
        if advisor.is_available():
            print("🧠 **Analisis AI (Gemma 4)**\n")
            ai_result = advisor.get_ai_analysis(signal_data)
            print(ai_result)
        else:
            print("⚠️ AI Advisor (Ollama) tidak tersedia.")
    
    print(f"\n_⚠️ Disclaimer: Bukan saran investasi._")


def cmd_portfolio(args):
    """Show portfolio summary with AI analysis."""
    print("📋 **Portfolio IHSG**\n")

    signals = get_all_signals()
    if not signals:
        print("❌ Gagal mengambil data portfolio.")
        return

    save_status(signals)

    advisor = AIAdvisor()

    if advisor.is_available():
        # Let AI do the full portfolio analysis
        ai_result = advisor.get_portfolio_analysis(signals)
        print(ai_result)
    else:
        # Fallback to manual formatting
        print(advisor._fallback_portfolio(signals))

    print(f"\n🕐 Waktu analisis: {datetime.now().strftime('%Y-%m-%d %H:%M:%S WIB')}")


def cmd_status(args):
    """Show last scan results without fetching new data."""
    status = load_status()

    if not status:
        print("📭 Belum ada data scan. Jalankan 'scan' terlebih dahulu.")
        return

    timestamp = status.get("timestamp", "unknown")
    signals = status.get("signals", [])

    print(f"📋 **Hasil Scan Terakhir** ({timestamp})\n")

    for s in signals:
        print(format_signal_text(s))
        print()

    buy_count = sum(1 for s in signals if s["signal"] == "BUY")
    sell_count = sum(1 for s in signals if s["signal"] == "SELL")
    hold_count = sum(1 for s in signals if s["signal"] == "HOLD")

    print(f"📊 **Ringkasan**: 🟢 BUY: {buy_count} | 🔴 SELL: {sell_count} | ⚪ HOLD: {hold_count}")
    print(f"\n_Data dari scan {timestamp}. Jalankan 'scan' untuk data terbaru._")


def cmd_tickers(args):
    """List all monitored tickers."""
    print("📈 **Saham yang Dipantau:**\n")
    for i, ticker in enumerate(Config.TICKERS, 1):
        print(f"  {i}. {ticker}")
    print(f"\nTotal: {len(Config.TICKERS)} saham")
    print(f"\n_Edit file .env untuk mengubah daftar saham._")


def cmd_ai_status(args):
    """Check AI (Ollama) connection status."""
    advisor = AIAdvisor()

    print("🤖 **Status AI Advisor**\n")
    print(f"Host: {advisor.host}")
    print(f"Model: {advisor.model}")
    print(f"Timeout: {advisor.timeout}s")

    if advisor.is_available():
        print(f"\n🟢 Status: **ONLINE** — AI siap digunakan")

        # Try to get model info
        try:
            response = requests.get(f"{advisor.host}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get("models", [])
                print(f"\n📦 Model yang tersedia di Ollama:")
                for m in models:
                    name = m.get("name", "unknown")
                    size = m.get("size", 0)
                    size_gb = size / (1024 ** 3)
                    print(f"  • {name} ({size_gb:.1f} GB)")
        except Exception:
            pass
    else:
        print(f"\n🔴 Status: **OFFLINE** — Tidak dapat terhubung ke Ollama")
        print(f"\n💡 Solusi:")
        print(f"  1. Pastikan Ollama terinstall: https://ollama.ai")
        print(f"  2. Jalankan: ollama serve")
        print(f"  3. Pull model: ollama pull {advisor.model}")


def main():
    parser = argparse.ArgumentParser(
        description="🦞 IHSG Trading Bot — OpenClaw Integration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Contoh penggunaan:
  python cli_trading.py scan                # Scan semua saham + AI analysis
  python cli_trading.py scan --no-ai        # Scan tanpa AI analysis
  python cli_trading.py check BBCA.JK       # Cek saham tertentu
  python cli_trading.py check BBCA          # .JK otomatis ditambahkan
  python cli_trading.py portfolio           # Ringkasan portfolio + AI
  python cli_trading.py status              # Hasil scan terakhir (cached)
  python cli_trading.py tickers             # Daftar saham yang dipantau
  python cli_trading.py ai-status           # Cek koneksi ke Ollama/Gemma4
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Perintah yang tersedia")

    # scan command
    scan_parser = subparsers.add_parser("scan", help="Scan semua saham")
    scan_parser.add_argument("--no-ai", action="store_true", help="Scan tanpa AI analysis")

    # check command
    check_parser = subparsers.add_parser("check", help="Cek saham tertentu")
    check_parser.add_argument("ticker", help="Kode saham (contoh: BBCA.JK atau BBCA)")
    check_parser.add_argument("--no-ai", action="store_true", help="Cek tanpa AI analysis")

    # portfolio command
    subparsers.add_parser("portfolio", help="Ringkasan portfolio dengan AI")

    # status command
    subparsers.add_parser("status", help="Lihat hasil scan terakhir")

    # tickers command
    subparsers.add_parser("tickers", help="Daftar saham yang dipantau")

    # ai-status command
    subparsers.add_parser("ai-status", help="Cek status koneksi AI (Ollama)")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    commands = {
        "scan": cmd_scan,
        "check": cmd_check,
        "portfolio": cmd_portfolio,
        "status": cmd_status,
        "tickers": cmd_tickers,
        "ai-status": cmd_ai_status,
    }

    cmd_func = commands.get(args.command)
    if cmd_func:
        cmd_func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    # Import requests here for ai-status command
    import requests
    main()
