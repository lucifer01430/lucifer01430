"""Run with python3 examples/send_once.py. Uses an in-memory SQLite database."""

import sqlite3
from contextlib import closing


def save_message(db, submission_id, message):
    """Reuse the same ID on retries. Give each new submission a fresh ID."""
    if not submission_id.strip() or not message.strip():
        raise ValueError("A submission ID and message are required")

    with db:
        result = db.execute(
            "INSERT INTO messages (submission_id, body) VALUES (?, ?) "
            "ON CONFLICT(submission_id) DO NOTHING",
            (submission_id, message),
        )
        if result.rowcount:
            return "saved"

        original = db.execute(
            "SELECT body FROM messages WHERE submission_id = ?", (submission_id,)
        ).fetchone()
        if original != (message,):
            raise ValueError("This ID belongs to a different message")
        return "already saved"


def demo():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE messages (submission_id TEXT PRIMARY KEY, body TEXT NOT NULL)")
        message = "Can we move the launch to Monday?"
        print("First click:", save_message(db, "request-01", message))
        # The response was lost. Retry the original request.
        print("Retry:", save_message(db, "request-01", message))
        print("Messages in the database:", db.execute("SELECT COUNT(*) FROM messages").fetchone()[0])


if __name__ == "__main__":
    demo()
