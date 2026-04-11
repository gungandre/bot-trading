import datetime
import os
import logging

logger = logging.getLogger(__name__)

class Notifier:
    def __init__(self, filename="signals.txt"):
        self.filename = filename

    def send_alert(self, signal_data):
        """
        Outputs the signal to console and appends to a file.
        """
        if not signal_data:
            return

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ticker = signal_data['ticker']
        signal = signal_data['signal']
        price = signal_data['price']
        rsi = signal_data['rsi']
        reason = signal_data['reason']

        message = (
            f"[{timestamp}] ALERT: {ticker}\n"
            f"SIGNAL: {signal} ({reason})\n"
            f"Price: {price} | RSI: {rsi}\n"
            f"----------------------------------------"
        )

        # Print to console
        if signal != "HOLD":
            print(f"\n\033[92m{message}\033[0m" if signal == "BUY" else f"\n\033[91m{message}\033[0m")
        else:
            logger.info(f"Monitor {ticker}: {signal} (Price: {price}, RSI: {rsi})")

        # Write to file if it's a real signal
        if signal != "HOLD":
            try:
                with open(self.filename, "a") as f:
                    f.write(message + "\n")
            except Exception as e:
                logger.error(f"Failed to write to signals file: {e}")
