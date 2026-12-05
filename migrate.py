import csv
import sqlite3

DB = "spending.sqlite3"

conn = sqlite3.connect(DB)
conn.execute("""create table if not exists expenses (
    date     text not null,
    category text not null,
    amount   real not null)""")

with open("data/spending.csv", newline="") as f:
    for row in csv.DictReader(f, skipinitialspace=True):
        conn.execute("insert into expenses values (?, ?, ?)",
                     (row["date"], row["category"], float(row["amount"])))

conn.commit()
count = conn.execute("select count(*) from expenses").fetchone()[0]
print(DB, "is ready:", count, "expenses")
conn.close()