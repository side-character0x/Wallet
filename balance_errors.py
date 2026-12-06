from flask import redirect, render_template, request, session, Blueprint
from db import Database

errors=Blueprint("balance_errors",__name__)

@errors.route("/borrow", methods=["GET","POST"])
def borrow():
    if request.method=="POST":
        amount=int(request.form.get("amount"))
        sender=request.form.get("sender") or "Unknown"
        user_id=session["user_id"]
        balance=Database().get_balance(user_id)+amount
        Database().add_transaction(session["user_id"],"Borrow",amount, "Borrowed", f"Borrowed from {sender}", balance)
        return redirect("/home")
    return render_template("borrow.html")

@errors.route("/loan", methods=["GET","POST"])
def loan():
    if request.method=="POST":
        amount=int(request.form.get("amount"))
        loaner=request.form.get("loaner") or "Unknown"
        interest=request.form.get("interest") or 0
        user_id=session["user_id"]
        balance=Database().get_balance(user_id)+amount
        Database().add_loan(user_id, amount, interest)
        Database().add_transaction(user_id,"Loan", amount, "Loaned", f"Loan from {loaner} at interest {interest}%", balance)
        return redirect("/home")
    return render_template("loan.html")


