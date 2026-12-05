import sqlite3

DB = "spending.sqlite3"

class ExpenseDB: #The Facade: the only place in the app that writes SQL.
    def __init__(self, path=DB):
        self.path = path

    def run(self, sql, values=()):
        #five moves, once: connect, execute, fetchall, commit, clsoe
        conn = sqlite3.connect(self.path)
        rows = conn.execute(sql, values).fetchall()
        conn.commit()
        conn.close()
        return rows

    def add(self, date, category, amount):
        self.run("insert into expenses values (?, ?, ?)", 
                 (date, category, amount))

    def by_category(self, month):
        #each category with its total for that month, biggest first
        return self.run("""select category, sum(amount) from expenses
                           where date like ? group by category
                           order by sum(amount) desc""", (month + "%",))