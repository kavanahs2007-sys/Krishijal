
import sqlite3
import os
from datetime import datetime

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "krishijal.db"
)


def get_connection():
    return sqlite3.connect(DATABASE)


def initialize_database():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farmer_name TEXT NOT NULL,
                village TEXT NOT NULL,
                crop TEXT NOT NULL,
                soil TEXT NOT NULL,
                temperature REAL,
                rainfall REAL,
                recommendation TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def save_recommendation(farmer, weather, advice):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO recommendations (
                farmer_name, village, crop, soil,
                temperature, rainfall, recommendation,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            farmer["name"],
            farmer["village"],
            farmer["crop"],
            farmer["soil"],
            weather["temperature"],
            weather["forecast_rainfall"],
            advice["recommendation"],
            datetime.now().isoformat(timespec="seconds")
        ))

        connection.commit()

    finally:
        connection.close()


def get_recommendation_history():
    connection = get_connection()

    try:
        connection.row_factory = sqlite3.Row

        cursor = connection.execute("""
            SELECT * FROM recommendations
            ORDER BY id DESC
            LIMIT 20
        """)

        records = [dict(row) for row in cursor.fetchall()]

        return records

    finally:
        connection.close()
