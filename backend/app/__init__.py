# backend/app/__init__.py
from flask import Flask
from pymongo import MongoClient
from config import Config

mongo = None  # global client, we'll init in create_app

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize MongoDB
    global mongo
    mongo = MongoClient(app.config['MONGODB_URI'])
    # Optional: ping to verify
    try:
        mongo.admin.command('ping')
        print("MongoDB connected successfully!")
    except Exception as e:
        print(f"MongoDB connection failed: {e}")

    # Make db accessible in routes if needed
    @app.before_request
    def before_request():
        pass  # can add here if needed

    # Health endpoint now checks DB too
    @app.route("/health")
    def health():
        try:
            mongo.admin.command('ping')
            db_status = "connected"
        except:
            db_status = "disconnected"
        return {"status": "ok", "db": db_status}, 200

    # We'll add blueprints/routes later
        # ... after health route

    @app.route("/test-price/<symbol>")
    def test_price(symbol):
        from app.utils.binance_client import BinanceService
        try:
            price = BinanceService.get_symbol_price(symbol.upper())
            return {"symbol": symbol.upper(), "price": price}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    return app