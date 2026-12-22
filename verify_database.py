import mysql.connector
from getpass import getpass

connection = None

try:

    username = input("MySQL username: ").strip() or "root"

    password = getpass("MySQL password: ")

    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user=username,
        password=password,
        database="social_engagement_db"
    )

    print("\nDatabase connection successful.")

    cursor = connection.cursor()

    cursor.execute("SHOW TABLES")

    tables = {row[0] for row in cursor.fetchall()}

    expected_tables = [
        "content",
        "performance_metrics",
        "comments",
        "sentiment_results",
        "trend_data",
        "experiments",
        "recommendations"
    ]

    print("\n========== DATABASE VERIFICATION ==========")

    for table in expected_tables:

        if table in tables:

            cursor.execute(f"SELECT COUNT(*) FROM `{table}`")

            count = cursor.fetchone()[0]

            print(f"[PASS] {table}: {count} records")

        else:

            print(f"[FAIL] {table}: Table missing")

    cursor.close()

except mysql.connector.Error as error:

    print("Database verification failed:", error)

finally:

    if connection and connection.is_connected():

        connection.close()

        print("\nDatabase connection closed.")
