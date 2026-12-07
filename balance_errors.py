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
        Database().add_balance(user_id, amount)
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
        Database().add_balance(user_id, amount)
        return redirect("/home")
    return render_template("loan.html")

@errors.route("/loan_return")
def loan_return():
    user_id=session["user_id"]
    loan_data=Database().get_loan_data(user_id)
    return render_template("loan_return.html", loan_data=loan_data)

@errors.route("/loan_return_data", methods=["POST","GET"])
def loan_return_data():
    if request.method=="POST":
        check=request.form.get("check")
        if not check:
            return redirect("/loan_return")
        loan_id,amount=check.split("/")
        user_id=session["user_id"]
        Database().remove_loan(loan_id,amount, user_id)
    return redirect("/loan_return")





