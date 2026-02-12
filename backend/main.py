# backend/main.py (add at top)
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# ... rest unchanged
from app import create_app

app = create_app()

if __name__ == "__main__":
    # Test Binance connection on startup
    from app.utils.binance_client import BinanceService
    BinanceService.get_test_connection()

    app.run(host="0.0.0.0", port=5001, debug=app.config["DEBUG"])