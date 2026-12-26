import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="crypto_user",
    password="Crypto@12345",
    database="CRYPTO_WAREHOUSE"
)

if conn.is_connected():
    print("MySQL Connected Successfully!")
    print("Database:", conn.database)

conn.close()