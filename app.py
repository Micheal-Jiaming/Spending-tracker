from flask import Flask, request, render_template
from expensedb import ExpenseDB, load_db
import spending as sp

app = Flask(__name__)
db = ExpenseDB()

@app.get("/summary")
def show_summary():
    month = request.args.get("month", "2026-10")
    lines = [f"{category}: ${total:.2f}" for category, total in db.by_category(month)]
    top = sp.top_category(load_db(), month)
    return render_template("summary.html", month = month, lines = lines, top = top)