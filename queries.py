import sqlite3

conn = sqlite3.connect("tickets.db")
cur = conn.cursor()

def run(title, sql):
    print("\n" + title)
    for row in cur.execute(sql):
        print(row)

# Query 1: How many tickets in each category?
run("Tickets per category:", """
    SELECT category, COUNT(*) AS total
    FROM tickets
    GROUP BY category
    ORDER BY total DESC
""")

# Query 2: Which tickets are high priority?
run("High priority tickets:", """
    SELECT id, category, summary
    FROM tickets
    WHERE priority = 'high'
""")

# Query 3: Category and priority together.
run("Category by priority:", """
    SELECT category, priority, COUNT(*) AS total
    FROM tickets
    GROUP BY category, priority
    ORDER BY category
""")

conn.close()
