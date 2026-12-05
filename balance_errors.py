from flask import redirect, render_template, request, session, Blueprint
from db import Database

errors=Blueprint("balance_errors",__name__)

@errors.route("/borrow", methods=["GET","POST"])
def borrow():
    if request.method=="POST":
        amount=request.form.get("amount")
        sender=request.form.get("sender") or "Unknown"
        Database().add_income(session["user_id"],"Borrow",amount, "Borrowed", f"Borrowed from {sender}")
    return render_template("borrow.html")

@errors.route("/loan", methods=["GET","POST"])
def loan():
    if request.method=="POST":
        amount=request.form.get("amount")
        loaner=request.form.get("loaner") or "Unknown"
        interest=request.form.get("interest") or 0
        Database().add_income(session["user_id"],"Loan", amount, "Loaned", f"Loan from {loaner} at {interest}/minutes")
    return render_template("loan.html")


