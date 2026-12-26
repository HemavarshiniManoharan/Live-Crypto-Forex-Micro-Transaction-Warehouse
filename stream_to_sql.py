
import requests
import time
from decimal import Decimal
from datetime import datetime, timezone

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# ==========================================
# STEP 1: MYSQL CONNECTION
# ==========================================

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="crypto_user",
    password="Crypto@12345",
    host="localhost",
    port=3306,
    database="CRYPTO_WAREHOUSE"
)

engine = create_engine(connection_url, pool_pre_ping=True)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))
        print("Connected successfully!")
        print("Database:", result.scalar())

except Exception as e:
    print("MySQL Connection Failed:", e)
    raise SystemExit

# ==========================================
# STEP 2: BINANCE ASSET CONFIGURATION
# ==========================================

assets = [
    {"asset_id": 1, "symbol": "BTCUSDT"},
    {"asset_id": 2, "symbol": "ETHUSDT"},
    {"asset_id": 3, "symbol": "SOLUSDT"},
    {"asset_id": 4, "symbol": "BNBUSDT"},
    {"asset_id": 5, "symbol": "XRPUSDT"},
    {"asset_id": 6, "symbol": "ADAUSDT"},
    {"asset_id": 7, "symbol": "DOGEUSDT"},
    {"asset_id": 8, "symbol": "TRXUSDT"},
    {"asset_id": 9, "symbol": "LINKUSDT"},
    {"asset_id": 10, "symbol": "USDCUSDT"}
]

exchange_id = 1

# ==========================================
# STEP 3: SQL INSERT QUERY
# ==========================================

insert_query = text("""
    INSERT INTO LIVE_TICKS
    (ASSETID, EXCHANGEID, PRICEUSD, VOLUME24H, RECORDEDAT)
    VALUES
    (:asset_id, :exchange_id, :price, :volume, :recorded_at)
""")

# ==========================================
# STEP 4: CONTINUOUS STREAMING
# ==========================================

print("Starting 10-asset market data streaming...")

cycle = 0

try:
    while True:

        cycle += 1
        successful_records = 0

        print(f"\n========== CYCLE {cycle} ==========")

        for asset in assets:

            try:
                symbol = asset["symbol"]
                asset_id = asset["asset_id"]

                url = (
                    "https://api.binance.com/api/v3/ticker/24hr"
                    f"?symbol={symbol}"
                )

                response = requests.get(url, timeout=10)
                response.raise_for_status()

                data = response.json()

                price = Decimal(data["lastPrice"])
                volume = Decimal(data["quoteVolume"])

                recorded_at = datetime.now(
                    timezone.utc
                ).replace(tzinfo=None)

                with engine.begin() as connection:
                    connection.execute(insert_query, {
                        "asset_id": asset_id,
                        "exchange_id": exchange_id,
                        "price": price,
                        "volume": volume,
                        "recorded_at": recorded_at
                    })

                successful_records += 1

                print(
                    f"{symbol} | Price: {price} | "
                    "Inserted Successfully"
                )

            except Exception as e:
                print(f"{asset['symbol']} failed: {e}")

        print("--------------------------------")
        print("Cycle completed!")
        print("Successful records:", successful_records)
        print("Next cycle in 15 seconds...")
        print("--------------------------------")

        time.sleep(15)

except KeyboardInterrupt:
    print("\nStreaming stopped by user.")

finally:
    engine.dispose()
    print("MySQL connection closed.")
