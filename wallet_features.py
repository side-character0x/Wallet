from flask import request, redirect, render_template, session, Blueprint
from db import Database

features=Blueprint("features",__name__)

@features.route("/income", methods=["GET","POST"])
def income():
    if request.method=="POST":
        income=request.form.get("amount")
        source=request.form.get("source") or "None"
        remarks=request.form.get("remarks") or "None"
        Database().add_income(session["user_id"], income, source, remarks)
        return render_template("home.html", income_added=True)
    return render_template("income.html")

@features.route("/expense", methods=["GET","POST"])
def expense():
    if request.method=="POST":
        expense=request.form.get("amount")
        category=request.form.get("category") or "None"
        remarks=request.form.get("remarks") or "None"
        Database().add_expense(session["user_id"], expense, category, remarks)
        return render_template("home.html", expense_added=True)
    return render_template("expense.html")

@features.route("/transactions")
def transactions():
    user_id=session["user_id"]
    history=Database().get_transactions(user_id)
    return render_template("transactions.html", history=history)
