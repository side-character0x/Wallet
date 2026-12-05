from flask import Flask, render_template, redirect, session, request, Blueprint
from db import Database
from wallet_auth import auth
from wallet_features import features
from balance_errors import errors

app=Flask(__name__)
app.secret_key="secret"

app.register_blueprint(auth)
app.register_blueprint(features)
app.register_blueprint(errors)

@app.route("/")
def root():
    return render_template("root.html")

@app.route("/home")
def home():
    username=session["username"]
    user_id=Database().get_user_id(username)
    session["user_id"]=user_id
    balance=Database().get_balance(user_id)
    return render_template("home.html", username=username, balance=balance)

app.run(debug=True)