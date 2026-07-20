import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "mysql"),
        port=int(os.getenv("MYSQL_PORT", 3306)),
        user=os.getenv("MYSQL_USER", "airflow"),
        password=os.getenv("MYSQL_PASSWORD", "airflow"),
        database=os.getenv("MYSQL_DATABASE", "ecommerce_data"),
    )
