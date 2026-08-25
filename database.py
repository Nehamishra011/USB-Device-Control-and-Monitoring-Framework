import sqlite3
from datetime import datetime

DB_NAME = "usb_events.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS usb_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            device_name TEXT,
            device_id TEXT,
            drive_letter TEXT,
            timestamp TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS blocked_devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT UNIQUE NOT NULL,
            device_name TEXT,
            blocked_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def log_event(event_type, device_name="", device_id="", drive_letter=""):
    conn = get_connection()

    conn.execute("""
        INSERT INTO usb_events
        (event_type, device_name, device_id, drive_letter, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        event_type,
        device_name,
        device_id,
        drive_letter,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_events():
    conn = get_connection()

    rows = conn.execute("""
        SELECT *
        FROM usb_events
        ORDER BY id DESC
        LIMIT 100
    """).fetchall()

    conn.close()

    return [dict(row) for row in rows]


def block_device(device_id, device_name):
    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO blocked_devices
            (device_id, device_name, blocked_at)
            VALUES (?, ?, ?)
        """, (
            device_id,
            device_name,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def unblock_device(device_id):
    conn = get_connection()

    conn.execute(
        "DELETE FROM blocked_devices WHERE device_id = ?",
        (device_id,)
    )

    conn.commit()
    conn.close()


def get_blocked_devices():
    conn = get_connection()

    rows = conn.execute("""
        SELECT *
        FROM blocked_devices
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return [dict(row) for row in rows]