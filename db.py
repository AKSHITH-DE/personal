import sqlite3

# Connects to existing file or creates a new one if missing
conn = sqlite3.connect(r"C:\Users\MAHIPATHI\Downloads\employees.db")
cursor = conn.cursor()

# 1. Create a table (only if it doesn't already exist)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        role TEXT,
        salary REAL
    )
""")

# 2. Insert (append) new rows using '?' placeholders to prevent SQL injection
new_employees = [
    ("Alice", "Engineer", 95000),
    ("Bob", "Designer", 82000),
    ("Charlie", "Manager", 105000),
]
cursor.executemany(
    "INSERT INTO employees (name, role, salary) VALUES (?, ?, ?)", new_employees
)

# Save (commit) changes to disk and close
conn.commit()
conn.close()


import sqlite3

conn = sqlite3.connect(r"C:\Users\MAHIPATHI\Downloads\employees.db")
cursor = conn.cursor()

# Read specific rows and columns using SQL filters
cursor.execute(
    "SELECT name, salary FROM employees WHERE salary > ?", (85000,)
)

for row in cursor.fetchall():
  print(row)
# Output:
# ('Alice', 95000.0)
# ('Charlie', 105000.0)

conn.close()