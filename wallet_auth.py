from flask import request, render_template, redirect, session, Blueprint
from db import Database

auth=Blueprint("auth",__name__)

@auth.route("/login", methods=["GET","POST"])
def login():
    if request.method=="GET":
        return render_template("login.html")
    username=request.form.get("name")
    password=request.form.get("password")
    check=Database().check_password(username,password)
    if check:
        session["username"]=username
        return redirect("/home")
    else:
        return render_template("login.html",error=True)

@auth.route("/signup", methods=["GET","POST"])
def signup():
    if request.method=="GET":
        return render_template("signup.html")
    username=request.form.get("name")
    password=request.form.get("password")
    confirm=request.form.get("confirm")
    currency=request.form.get("currency")
    if Database().check_username(username):
        return render_template("signup.html", error=True)
    if not password==confirm:
        return render_template("signup.html", confirm_error=True)
    Database().add_user(username,password,currency)
    session["username"]=username
    session["currency"]=currency
    return redirect("/home")