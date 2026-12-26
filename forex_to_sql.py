
import requests
import time
from decimal import Decimal
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# ==================================================
# 1. CONFIGURATION
# ==================================================

API_KEY = "c1b967c154db4e88b93e9326ff0c6dcd"
API_URL = "https://api.twelvedata.com/time_series"

FOREX_PAIRS = [
    "EUR/USD",
    "GBP/USD",
    "USD/JPY",
    "USD/INR",
    "AUD/USD"
]

BACKFILL_SIZE = 400

COLLECTION_INTERVAL = 900  # 15 minutes
REQUEST_DELAY = 10         # 10 seconds between requests
MAX_RETRIES = 5

# ==================================================
# 2. MYSQL CONNECTION
# ==================================================

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="crypto_user",
    password="Crypto@12345",
    host="localhost",
    port=3306,
    database="CRYPTO_WAREHOUSE"
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True
)

# ==================================================
# 3. LOAD FOREX PAIR IDs
# ==================================================

with engine.connect() as connection:

    pair_records = connection.execute(
        text("""
            SELECT PairID, PairSymbol
            FROM FOREX_PAIRS
        """)
    ).mappings().all()

pair_id_map = {
    row["PairSymbol"]: row["PairID"]
    for row in pair_records
}

for symbol in FOREX_PAIRS:

    if symbol not in pair_id_map:
        raise ValueError(
            f"{symbol} is missing from FOREX_PAIRS"
        )

print("MySQL Connected Successfully!")
print("Forex pairs loaded:", len(pair_id_map))

# ==================================================
# 4. MYSQL INSERT / UPDATE QUERY
# ==================================================

insert_query = text("""
    INSERT INTO FOREX_RATES
    (
        PairID,
        OpenPrice,
        HighPrice,
        LowPrice,
        ClosePrice,
        RecordedAt
    )
    VALUES
    (
        :pair_id,
        :open_price,
        :high_price,
        :low_price,
        :close_price,
        :recorded_at
    )
    ON DUPLICATE KEY UPDATE

        OpenPrice = VALUES(OpenPrice),
        HighPrice = VALUES(HighPrice),
        LowPrice = VALUES(LowPrice),
        ClosePrice = VALUES(ClosePrice)
""")

# ==================================================
# 5. API REQUEST WITH RATE-LIMIT HANDLING
# ==================================================

def make_api_request(params):

    for attempt in range(MAX_RETRIES):

        try:

            response = requests.get(
                API_URL,
                params=params,
                timeout=30
            )

            if response.status_code == 429:

                wait_time = min(
                    60 * (2 ** attempt),
                    900
                )

                print(
                    f"Rate limit reached. "
                    f"Waiting {wait_time} seconds..."
                )

                time.sleep(wait_time)
                continue

            response.raise_for_status()

            data = response.json()

            if data.get("status") == "ok":
                return data

            message = data.get(
                "message",
                str(data)
            )

            if "rate limit" in message.lower():

                wait_time = min(
                    60 * (2 ** attempt),
                    900
                )

                print(
                    f"API limit reached. "
                    f"Waiting {wait_time} seconds..."
                )

                time.sleep(wait_time)
                continue

            raise Exception(message)

        except requests.exceptions.Timeout:

            print("API request timed out.")

            if attempt < MAX_RETRIES - 1:
                time.sleep(15)
                continue

            raise

        except requests.exceptions.ConnectionError:

            print("Network connection error.")

            if attempt < MAX_RETRIES - 1:
                time.sleep(15)
                continue

            raise

    raise Exception(
        "Maximum API retries exceeded."
    )

# ==================================================
# 6. FETCH AND STORE FOREX DATA
# ==================================================

def collect_forex_data(symbol, outputsize):

    params = {
        "symbol": symbol,
        "interval": "1min",
        "outputsize": outputsize,
        "timezone": "UTC",
        "apikey": API_KEY
    }

    data = make_api_request(params)

    records = []

    for candle in data["values"]:

        recorded_at = datetime.strptime(
            candle["datetime"],
            "%Y-%m-%d %H:%M:%S"
        )

        records.append({

            "pair_id": pair_id_map[symbol],

            "open_price": Decimal(
                candle["open"]
            ),

            "high_price": Decimal(
                candle["high"]
            ),

            "low_price": Decimal(
                candle["low"]
            ),

            "close_price": Decimal(
                candle["close"]
            ),

            "recorded_at": recorded_at
        })

    if records:

        with engine.begin() as connection:

            connection.execute(
                insert_query,
                records
            )

    print(
        f"{symbol} | Retrieved: {len(records)} "
        f"| MySQL Insert/Update Successful"
    )

    return len(records)

# ==================================================
# 7. INITIAL HISTORICAL BACKFILL
# ==================================================

def historical_backfill():

    print(
        "\n========== HISTORICAL BACKFILL =========="
    )

    for symbol in FOREX_PAIRS:

        try:

            collect_forex_data(
                symbol,
                BACKFILL_SIZE
            )

        except Exception as error:

            print(
                f"Backfill error for {symbol}: {error}"
            )

        time.sleep(REQUEST_DELAY)

# ==================================================
# 8. CONTINUOUS DATA COLLECTION
# ==================================================

def continuous_collection():

    print(
        "\n========== CONTINUOUS COLLECTION =========="
    )

    print("Collection interval: 15 minutes")
    print("Request delay: 10 seconds")
    print("Press CTRL + C to stop.")

    while True:

        cycle_start = time.time()

        print(
            "\n========== NEW COLLECTION CYCLE =========="
        )

        for symbol in FOREX_PAIRS:

            try:

                collect_forex_data(
                    symbol,
                    2
                )

            except Exception as error:

                print(
                    f"Error for {symbol}: {error}"
                )

            time.sleep(REQUEST_DELAY)

        elapsed_time = time.time() - cycle_start

        remaining_time = max(
            0,
            COLLECTION_INTERVAL - elapsed_time
        )

        print(
            f"\nCycle completed in "
            f"{elapsed_time:.1f} seconds."
        )

        print(
            f"Next collection in "
            f"{remaining_time:.1f} seconds."
        )

        time.sleep(remaining_time)

# ==================================================
# 9. MAIN EXECUTION
# ==================================================

try:

    historical_backfill()

    continuous_collection()

except KeyboardInterrupt:

    print(
        "\nForex data collection stopped by user."
    )

finally:

    engine.dispose()

    print("MySQL connection closed.")
