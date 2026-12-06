from flask import Flask, request, render_template, redirect
from expensedb import ExpenseDB, load_db
import spending as sp

app = Flask(__name__) #The controller: every route lives here
db = ExpenseDB()

@app.get("/summary")
def show_summary():
    month = request.args.get("month", "2026-10")
    lines = [f"{category}: ${total:.2f}" for category, total in db.by_category(month)]
    top = sp.top_category(load_db(), month)
    return render_template("summary.html", month = month, lines = lines, top = top)

@app.get("/")
def show_home():
    lines = [f"{date} {category} ${amount:.2f}" for date, category, amount in db.recent()]
    return render_template("home.html", lines = lines)

@app.post("/add")
def add_expense():
    db.add(request.form["date"],
           request.form["category"],
           float(request.form["amount"]))
    return redirect('/')