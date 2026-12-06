from flask import request, redirect, render_template, session, Blueprint
from db import Database

features=Blueprint("features",__name__)

@features.route("/income", methods=["GET","POST"])
def income():
    if request.method=="POST":
        income=int(request.form.get("amount"))
        source=request.form.get("source") or "None"
        remarks=request.form.get("remarks") or "None"
        user_id=session["user_id"]
        balance=Database().get_balance(user_id)+income
        Database().add_transaction(user_id, "Income", income, source, remarks, balance)
        username=session["username"]
        return render_template("home.html", income_added=True, username=username, balance=balance)
    return render_template("income.html")

@features.route("/expense", methods=["GET","POST"])
def expense():
    if request.method=="POST":
        expense=int(request.form.get("amount"))
        category=request.form.get("category") or "None"
        remarks=request.form.get("remarks") or "None"
        user_id=session["user_id"]
        username=session["username"]
        current_balance=Database().get_balance(user_id)-expense
        if current_balance<0:
            return render_template("balance_warning.html", current_balance=current_balance+expense, expense=expense)
        Database().add_transaction(user_id, "Expense", expense, category, remarks, current_balance)
        return render_template("home.html", expense_added=True, username=username, balance=current_balance)
    return render_template("expense.html")

@features.route("/transactions")
def transactions():
    user_id=session["user_id"]
    history=Database().get_transactions(user_id)
    return render_template("transactions.html", history=history)


