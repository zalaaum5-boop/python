# Q9. CONNECT PYTHON WITH DATABASE AND EXECUTE SQL QUERIES

import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student(
    id INTEGER,
    name TEXT,
    marks INTEGER
)
""")

cur.execute("INSERT INTO student VALUES(1, 'Aum', 85)")
cur.execute("INSERT INTO student VALUES(2, 'Rahul', 75)")

cur.execute("SELECT * FROM student")

for row in cur:
    print(row)

con.commit()
con.close()
