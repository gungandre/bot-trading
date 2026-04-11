import requests
import json
import logging
import os

logger = logging.getLogger(__name__)


class AIAdvisor:
    """
    Connects to Gemma 4 via Ollama API for intelligent trading analysis.
    Sends technical indicator data and receives natural-language recommendations.
    """

    def __init__(self, host=None, model=None):
        self.host = host or os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
        self.model = model or os.getenv("OLLAMA_MODEL", "gemma4:e4b")
        self.timeout = int(os.getenv("OLLAMA_TIMEOUT", 120))
        self.system_prompt = (
            "Kamu adalah analis saham Indonesia yang sangat berpengalaman dan profesional. "
            "Tugasmu adalah memberikan analisis teknikal singkat dan actionable berdasarkan "
            "data indikator yang diberikan (RSI, SMA, harga). "
            "Aturan:\n"
            "1. Gunakan Bahasa Indonesia yang mudah dipahami\n"
            "2. Berikan analisis kondisi tren saat ini\n"
            "3. Sebutkan level support/resistance jika relevan\n"
            "4. Berikan rekomendasi singkat (BUY/SELL/HOLD) dengan alasan\n"
            "5. Gunakan emoji untuk readability (📈📉🔴🟢⚠️)\n"
            "6. Batasi jawaban maksimal 150 kata\n"
            "7. Tambahkan disclaimer singkat di akhir\n"
            "8. Format output agar mudah dibaca di Telegram (gunakan line breaks)"
        )

    def is_available(self):
        """Check if Ollama server is running and accessible."""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception:
            return False

    def get_ai_analysis(self, signal_data):
        """
        Send signal data to Gemma 4 for intelligent analysis.

        Args:
            signal_data: dict with keys: ticker, price, rsi, sma_short, sma_long, signal, reason

        Returns:
            str: AI-generated analysis text, or fallback message if unavailable
        """
        if not signal_data:
            return "❌ Tidak ada data untuk dianalisis."

        # Build the prompt with trading data
        prompt = self._build_prompt(signal_data)

        try:
            logger.info(f"Requesting AI analysis for {signal_data.get('ticker', 'unknown')}...")

            response = requests.post(
                f"{self.host}/api/chat",
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": self.system_prompt},
                        {"role": "user", "content": prompt}
                    ],
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9,
                        "num_predict": 2048,
                    }
                },
                timeout=self.timeout
            )

            if response.status_code == 200:
                result = response.json()
                ai_text = result.get("message", {}).get("content", "").strip()
                if ai_text:
                    logger.info(f"AI analysis received for {signal_data.get('ticker', 'unknown')}")
                    return ai_text
                else:
                    return self._fallback_analysis(signal_data)
            else:
                logger.error(f"Ollama API error: {response.status_code} - {response.text}")
                return self._fallback_analysis(signal_data)

        except requests.exceptions.Timeout:
            logger.warning("Ollama request timed out, using fallback analysis")
            return self._fallback_analysis(signal_data)
        except requests.exceptions.ConnectionError:
            logger.warning("Cannot connect to Ollama, using fallback analysis")
            return self._fallback_analysis(signal_data)
        except Exception as e:
            logger.error(f"Unexpected error in AI analysis: {e}")
            return self._fallback_analysis(signal_data)

    def get_portfolio_analysis(self, all_signals):
        """
        Analyze entire portfolio at once for a comprehensive overview.

        Args:
            all_signals: list of signal_data dicts

        Returns:
            str: AI-generated portfolio analysis
        """
        if not all_signals:
            return "❌ Tidak ada data portfolio untuk dianalisis."

        prompt = self._build_portfolio_prompt(all_signals)

        try:
            logger.info("Requesting AI portfolio analysis...")

            response = requests.post(
                f"{self.host}/api/chat",
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": self.system_prompt},
                        {"role": "user", "content": prompt}
                    ],
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9,
                        "num_predict": 4096,
                    }
                },
                timeout=self.timeout
            )

            if response.status_code == 200:
                result = response.json()
                ai_text = result.get("message", {}).get("content", "").strip()
                if ai_text:
                    return ai_text
                else:
                    return self._fallback_portfolio(all_signals)
            else:
                return self._fallback_portfolio(all_signals)

        except Exception as e:
            logger.error(f"Error in portfolio analysis: {e}")
            return self._fallback_portfolio(all_signals)

    def _build_prompt(self, signal_data):
        """Build a structured prompt from signal data."""
        ticker = signal_data.get("ticker", "N/A")
        price = signal_data.get("price", 0)
        rsi = signal_data.get("rsi", 0)
        sma_short = signal_data.get("sma_short", 0)
        sma_long = signal_data.get("sma_long", 0)
        signal = signal_data.get("signal", "HOLD")
        reason = signal_data.get("reason", "")

        prompt = (
            f"Analisis saham berikut:\n\n"
            f"Ticker: {ticker}\n"
            f"Harga Terakhir: Rp {price:,.0f}\n"
            f"RSI (14): {rsi}\n"
            f"SMA 20: Rp {sma_short:,.0f}\n"
            f"SMA 50: Rp {sma_long:,.0f}\n"
            f"Sinyal Teknikal: {signal}\n"
        )

        if reason:
            prompt += f"Alasan Sinyal: {reason}\n"

        # Add context about SMA positioning
        if sma_short > sma_long:
            prompt += "Posisi SMA: SMA 20 di ATAS SMA 50 (bullish alignment)\n"
        elif sma_short < sma_long:
            prompt += "Posisi SMA: SMA 20 di BAWAH SMA 50 (bearish alignment)\n"

        # Add RSI context
        if rsi < 30:
            prompt += "Kondisi RSI: OVERSOLD (di bawah 30)\n"
        elif rsi > 70:
            prompt += "Kondisi RSI: OVERBOUGHT (di atas 70)\n"
        elif rsi > 50:
            prompt += "Kondisi RSI: Bullish zone (di atas 50)\n"
        else:
            prompt += "Kondisi RSI: Bearish zone (di bawah 50)\n"

        prompt += "\nBerikan analisis singkat dan rekomendasi."

        return prompt

    def _build_portfolio_prompt(self, all_signals):
        """Build a portfolio-level analysis prompt."""
        prompt = "Analisis portfolio saham IHSG berikut secara keseluruhan:\n\n"

        for s in all_signals:
            emoji = "🟢" if s.get("signal") == "BUY" else "🔴" if s.get("signal") == "SELL" else "⚪"
            prompt += (
                f"{emoji} {s.get('ticker', 'N/A')}: "
                f"Harga Rp {s.get('price', 0):,.0f} | "
                f"RSI {s.get('rsi', 0)} | "
                f"Sinyal: {s.get('signal', 'HOLD')}"
            )
            if s.get("reason"):
                prompt += f" ({s.get('reason')})"
            prompt += "\n"

        prompt += (
            "\nBerikan:\n"
            "1. Ringkasan kondisi pasar secara keseluruhan\n"
            "2. Saham mana yang paling menarik dan mengapa\n"
            "3. Rekomendasi aksi prioritas\n"
            "4. Risk assessment singkat"
        )

        return prompt

    def _fallback_analysis(self, signal_data):
        """Generate a basic analysis when AI is unavailable."""
        ticker = signal_data.get("ticker", "N/A")
        price = signal_data.get("price", 0)
        rsi = signal_data.get("rsi", 0)
        signal = signal_data.get("signal", "HOLD")
        reason = signal_data.get("reason", "")
        sma_short = signal_data.get("sma_short", 0)
        sma_long = signal_data.get("sma_long", 0)

        emoji = "🟢" if signal == "BUY" else "🔴" if signal == "SELL" else "⚪"

        text = (
            f"📊 **{ticker}** — Analisis Teknikal\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"💰 Harga: Rp {price:,.0f}\n"
            f"📉 RSI (14): {rsi}\n"
            f"📈 SMA 20: Rp {sma_short:,.0f}\n"
            f"📈 SMA 50: Rp {sma_long:,.0f}\n"
            f"{emoji} Sinyal: **{signal}**\n"
        )

        if reason:
            text += f"📌 Alasan: {reason}\n"

        text += (
            f"\n⚠️ _AI Advisor offline — analisis otomatis._\n"
            f"_Disclaimer: Bukan saran investasi._"
        )

        return text

    def _fallback_portfolio(self, all_signals):
        """Generate a basic portfolio summary when AI is unavailable."""
        buy_count = sum(1 for s in all_signals if s.get("signal") == "BUY")
        sell_count = sum(1 for s in all_signals if s.get("signal") == "SELL")
        hold_count = sum(1 for s in all_signals if s.get("signal") == "HOLD")

        text = "📋 **Ringkasan Portfolio IHSG**\n"
        text += "━━━━━━━━━━━━━━━━━━━━\n\n"

        for s in all_signals:
            emoji = "🟢" if s.get("signal") == "BUY" else "🔴" if s.get("signal") == "SELL" else "⚪"
            text += (
                f"{emoji} **{s.get('ticker', 'N/A')}** — "
                f"Rp {s.get('price', 0):,.0f} | "
                f"RSI {s.get('rsi', 0)} | "
                f"{s.get('signal', 'HOLD')}\n"
            )

        text += (
            f"\n📊 Ringkasan: "
            f"🟢 BUY: {buy_count} | "
            f"🔴 SELL: {sell_count} | "
            f"⚪ HOLD: {hold_count}\n"
            f"\n⚠️ _AI Advisor offline — data mentah._\n"
            f"_Disclaimer: Bukan saran investasi._"
        )

        return text
