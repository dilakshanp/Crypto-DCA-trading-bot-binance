# backend/app/utils/binance_client.py
from binance.client import Client
from binance.enums import *
from config import Config
import logging

logger = logging.getLogger(__name__)

class BinanceService:
    _client = None

    @classmethod
    def get_client(cls):
        if cls._client is None:
            cls._client = Client(
                api_key=Config.BINANCE_API_KEY,
                api_secret=Config.BINANCE_API_SECRET,
                testnet=Config.BINANCE_TESTNET,
                # Optional: increase timeout if network is slow
                requests_params={"timeout": 30},
            )
            logger.info(f"Binance client initialized (Testnet: {Config.BINANCE_TESTNET})")
        return cls._client

    @classmethod
    def get_test_connection(cls):
        """Quick ping to verify connection"""
        client = cls.get_client()
        try:
            server_time = client.get_server_time()
            logger.info(f"Binance connected - server time: {server_time['serverTime']}")
            return True
        except Exception as e:
            logger.error(f"Binance connection failed: {e}")
            return False

    # Example helper: get current price (we'll use later)
    @classmethod
    def get_symbol_price(cls, symbol: str = "BTCUSDT"):
        client = cls.get_client()
        ticker = client.get_symbol_ticker(symbol=symbol)
        return float(ticker["price"])