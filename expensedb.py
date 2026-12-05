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

    def all(self):
        return self.run("select date, category, amount from expenses")

    def recent(self, limit=10):
        return self.run("select date, category, amount from expenses order by date desc limit ?", (limit,))

def load_db(path=DB): #The adapter: rows of tuples in, M1's dict out
    data = {}
    for date, category, amount in ExpenseDB(path).all():
        if category not in data:
            data[category] = []
        data[category].append((date, amount))
    return data