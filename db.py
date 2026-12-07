import sqlite3
from datetime import datetime, timedelta, date

class Database:
    def __init__(self):
        self.conn=sqlite3.connect("wallet.db")
        self.conn.row_factory=sqlite3.Row
        self.cur=self.conn.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS auth(id INTEGER PRIMARY KEY, username TEXT, password TEXT, currency TEXT)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS user_history(user_id INTEGER, type TEXT, amount INTEGER, source TEXT, remarks TEXT, balance INTEGER, date TEXT)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS user_data(user_id INTEGER, balance INTEGER, loan INTEGER)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS loan_data(loan_id INTEGER PRIMARY KEY, user_id INTEGER, loan INTEGER, interest INTEGER, issue_time TEXT)")

    def check_username(self,username):
        check=self.cur.execute("SELECT * FROM auth WHERE username=?",(username,)).fetchall()
        self.conn.close()
        if check:
            return True
        else:
            return False

    def add_user(self, username, password, currency):
        self.cur.execute("INSERT INTO auth(username, password, currency) VALUES(?,?,?)",(username,password,currency))
        user_id=self.cur.lastrowid
        self.cur.execute("INSERT INTO user_data(user_id,balance,loan) VALUES(?,?,?)",(user_id,0,0))
        self.conn.commit()
        self.conn.close()

    def check_password(self,username, password):
        db_data=self.cur.execute("SELECT password FROM auth WHERE username=?",(username,)).fetchone()
        self.conn.close()
        if db_data is None:
            return False
        if db_data["password"]==password:
            return True
        else:
            return False

    def get_user_id(self,username):
        db_data=self.cur.execute("SELECT id FROM auth WHERE username=?",(username,)).fetchone()
        self.conn.close()
        return db_data["id"]


    def add_balance(self, user_id, amount):
        self.cur.execute("UPDATE user_data SET balance=balance+? WHERE user_id=?",(amount, user_id))
        self.conn.commit()
        self.conn.close()
        return

    def reduce_balance(self, user_id, amount):
        self.cur.execute("UPDATE user_data SET balance=balance-? WHERE user_id=?",(amount, user_id))
        self.conn.commit()
        self.conn.close()
        return

    def add_transaction(self, user_id, type, amount, source, remarks, balance):
        today=date.today()
        self.cur.execute("INSERT INTO user_history(user_id, type, amount, source, remarks, balance, date) VALUES(?,?,?,?,?,?,?)",(user_id,type, amount, source, remarks, balance, today))
        self.conn.commit()
        self.conn.close()
        return

    def get_transactions(self, user_id, custom_data=False):
        if custom_data:
            db_data=self.cur.execute("SELECT * FROM user_history WHERE user_id=? AND type=?",(user_id, custom_data)).fetchall()
            user_data=[[data["type"], data["amount"], data["source"], data["remarks"], data["date"]] for data in db_data]
            self.conn.close()
            return user_data
        db_data=self.cur.execute("SELECT * FROM user_history WHERE user_id=?",(user_id,)).fetchall()
        user_data=[[data["type"],data["amount"],data["source"],data["remarks"],data["balance"], data["date"]] for data in db_data]
        self.conn.close()
        return user_data

    def get_balance(self,user_id):
        db_data=self.cur.execute("SELECT balance FROM user_data WHERE user_id=?",(user_id,)).fetchone()
        self.conn.close()
        return db_data["balance"]

    def add_loan(self, user_id, amount, interest):
        current_time=datetime.now().strftime("%H:%M:%S")
        self.cur.execute("INSERT INTO loan_data(user_id, loan, interest, issue_time) VALUES(?,?,?,?)",(user_id, amount, interest, current_time))
        self.cur.execute("UPDATE user_data SET loan=loan+? WHERE user_id=?",(amount, user_id))
        self.conn.commit()
        self.conn.close()
        return

    def get_total_data(self,user_id,type,interval=30):
        today=datetime.today()
        required_date=today-timedelta(days=interval)
        user_data=self.cur.execute("SELECT amount FROM user_history WHERE user_id=? AND type=? AND date>=?",(user_id, type,required_date)).fetchall()
        total=sum([data["amount"] for data in user_data])
        self.conn.close()
        return total

    def get_loan_data(self, user_id):
        db_data=self.cur.execute("SELECT * FROM loan_data WHERE user_id=?",(user_id,)).fetchall()
        loan_data=[[data["loan_id"], data["loan"], data["interest"], data["issue_time"]] for data in db_data]
        self.conn.close()
        return loan_data

    def remove_loan(self, loan_id, amount, user_id):
        self.cur.execute("DELETE FROM loan_data WHERE loan_id=?",(loan_id,))
        self.cur.execute("UPDATE user_data SET balance=balance-? WHERE user_id=?",(amount, user_id))
        self.cur.execute("UPDATE user_data SET loan=loan-? WHERE user_id=?",(amount, user_id))
        self.conn.commit()
        self.conn.close()



