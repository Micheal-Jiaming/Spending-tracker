# Spending Tracker: Milestone 1
My app answers: which category did most of my money go toward this month?

Files: data/spending.csv (date, category, amount), spending.py (functions), question.ipynb (answers)

How to run: open question.ipynb and choose Restart and Run All.
It prints two self-checks, then three answers:
1. Which category did most of your spending go toward this month?
2. Which do you spend more on: groceries or dining out?
3. Comparing October and November, in which month did you spend more?

## How to run the app

1. Install the packages: 'pip install -r requirements.txt'
2. Build the database from the CSV: 'python migrate.py'
   (run it once; it prints 'spending.sqlite3 is ready: 12 expenses')
3. Start the app: 'flask run'
4. Open http://127.0.0.1:5000/ to add an expense,
   and http://127.0.0.1:5000/summary to see which category got the most money this month.

## Where the patterns live
- Facade: 'ExpenseDB' in 'expensedb.py', the only place that writes SQL
- Adapter: 'load_db' in 'expensedb.py', turns database rows into the dict 'spending.py' expects
- MVC: model 'ExpenseDB', views in 'templates/', controller routes in 'app.py'