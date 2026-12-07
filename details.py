from flask import request, redirect, render_template, session, Blueprint
from db import Database

detail=Blueprint("detail",__name__)

@detail.route("/income_detail")
def income_detail():
    user_id=session["user_id"]
    username=session["username"]
    balance=Database().get_balance(user_id)
    income_data=Database().get_transactions(user_id, custom_data="Income")
    return render_template("detail.html", data_list=income_data, username=username, balance=balance)

@detail.route("/expense_detail")
def expense_detail():
    user_id=session["user_id"]
    username=session["username"]
    balance=Database().get_balance(user_id)
    expense_data=Database().get_transactions(user_id, custom_data="Expense")
    return render_template("detail.html", data_list=expense_data, username=username, balance=balance)

@detail.route("/loan_detail")
def loan_detail():
    user_id=session["user_id"]
    username=session["username"]
    balance=Database().get_balance(user_id)
    loan_data=Database().get_transactions(user_id, custom_data="Loan")
    return render_template("detail.html", username=username, data_list=loan_data, balance=balance)

@detail.route("/borrow_detail")
def borrow_detail():
    user_id=session["user_id"]
    username=session["username"]
    balance=Database().get_balance(user_id)
    borrow_data=Database().get_transactions(user_id, custom_data="Borrow")
    return render_template("detail.html", username=username, balance=balance, data_list=borrow_data)