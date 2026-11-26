import json
import sqlite3

# 1. Load the results we saved earlier.
with open("results.json") as f:
    results = json.load(f)

# 2. Open (or create) the database file.
conn = sqlite3.connect("tickets.db")
cur = conn.cursor()

# 3. Create a table. If it already exists, remove it first so we start fresh.
cur.execute("DROP TABLE IF EXISTS tickets")
cur.execute("""
CREATE TABLE tickets (
    id INTEGER PRIMARY KEY,
    text TEXT,
    category TEXT,
    priority TEXT,
    summary TEXT,
    first_step TEXT
)
""")

# 4. Add one row per ticket.
for r in results:
    cur.execute(
        "INSERT INTO tickets (id, text, category, priority, summary, first_step) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (r["id"], r["text"], r["category"], r["priority"], r["summary"], r["first_step"]),
    )

conn.commit()   # save the changes
conn.close()
print("Saved", len(results), "tickets to tickets.db")