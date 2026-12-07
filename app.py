from flask import Flask, render_template, redirect, session, request, Blueprint
from db import Database
from wallet_auth import auth
from wallet_features import features
from balance_errors import errors
from details import detail
import sys
import os
import threading
import time
import webbrowser

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
    template_folder = os.path.join(BASE_DIR, 'templates')
    app = Flask(__name__, template_folder=template_folder)
else:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app = Flask(__name__)

os.chdir(BASE_DIR)
app.secret_key="secret"

app.register_blueprint(auth)
app.register_blueprint(features)
app.register_blueprint(errors)
app.register_blueprint(detail)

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

def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Thread(target=open_browser, daemon=True).start()
    app.run() 