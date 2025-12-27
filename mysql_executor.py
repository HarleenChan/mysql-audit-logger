import mysql.connector
import getpass
from logger import log_query

MUTATING_QUERIES = {
    "INSERT", "UPDATE", "DELETE",
    "CREATE", "ALTER", "DROP", "TRUNCATE"
}

def execute_mysql(query: str, config: dict, env="mysql"):
    user = getpass.getuser()
    query_type = query.strip().split()[0].upper()

    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()

    try:
        cursor.execute(query)

        # always consume results if any
        if cursor.with_rows:
            cursor.fetchall()

        # commit & log only for mutations
        if query_type in MUTATING_QUERIES:
            conn.commit()
            log_query(query, user=user, env=env)

        print(f"MySQL executed: {query_type}")

    except Exception as e:
        conn.rollback()
        print("MySQL error:", e)

    finally:
        cursor.close()
        conn.close()
