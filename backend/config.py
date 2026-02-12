# backend/config.py
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env from project root

class Config:
    # Binance
    BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
    BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")
    BINANCE_TESTNET = os.getenv("BINANCE_TESTNET", "false").lower() == "true"

    # MongoDB
    MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/royalq_bot")

    # Bot defaults (can be overridden per strategy later)
    BASE_ORDER_USDT = float(os.getenv("BOT_BASE_ORDER_USDT", 10))
    PRICE_STEP_PCT = float(os.getenv("BOT_PRICE_STEP_PCT", 1.0))
    TAKE_PROFIT_PCT = float(os.getenv("BOT_TAKE_PROFIT_PCT", 1.0))
    DCA_MULTIPLIER = float(os.getenv("BOT_DCA_MULTIPLIER", 2.0))
    MAX_DCA_LEVELS = int(os.getenv("BOT_MAX_DCA_LEVELS", 8))

    # Flask
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-super-secret-change-me")
    DEBUG = os.getenv("FLASK_DEBUG", "true").lower() == "true"