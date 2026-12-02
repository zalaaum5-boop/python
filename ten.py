# Q10. RETRIEVE RECORDS USING fetchone(), fetchmany() AND fetchall().

import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("SELECT * FROM student")

print("Fetch one:")
print(cur.fetchone())

print("Fetch many:")
print(cur.fetchmany(2))

print("Fetch all:")
print(cur.fetchall())

con.close()
