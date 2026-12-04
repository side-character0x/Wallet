import sqlite3

class Database:
    def __init__(self):
        self.conn=sqlite3.connect("wallet.db")
        self.conn.row_factory=sqlite3.Row
        self.cur=self.conn.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS auth(id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS user_history(user_id INTEGER, type TEXT, amount INTEGER, field TEXT, remarks TEXT)")
        self.cur.execute("CREATE TABLE IF NOT EXISTS user_data(user_id INTEGER, balance INTEGER)")

    def check_username(self,username):
        check=self.cur.execute("SELECT * FROM auth WHERE username=?",(username,)).fetchall()
        self.conn.close()
        if check:
            return True
        else:
            return False

    def add_user(self, username, password):
        self.cur.execute("INSERT INTO auth(username, password) VALUES(?,?)",(username,password))
        user_id=self.cur.lastrowid
        self.cur.execute("INSERT INTO user_data(user_id,balance) VALUES(?,?)",(user_id,0))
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

    def add_income(self,user_id,amount,source,remarks):
        self.cur.execute("INSERT INTO user_data(user_id, type, amount, field, remarks) VALUES(?,?,?,?,?)",(user_id,"Income", amount, source, remarks))
        self.conn.commit()
        self.conn.close()
        return

    def add_expense(self, user_id, amount, category, remarks):
        self.cur.execute("INSERT INTO user_data(user_id, type, amount, field, remarks) VALUES(?,?,?,?,?)",(user_id,"Expense", amount, category, remarks))
        self.conn.commit()
        self.conn.close()
        return

    def get_transactions(self, user_id):
        db_data=self.cur.execute("SELECT * FROM user_data WHERE user_id=?",(user_id,)).fetchall()
        user_data=[[data["type"],data["amount"],data["field"],data["remarks"]] for data in db_data]
        self.conn.close()
        return user_data

    def add_balance(self, user_id, amount):
        self.cur.execute("UPDATE user_data SET balance=balance+? WHERE user_id=?",(amount,user_id))
        self.conn.commit()
        self.conn.close()
        return

    def reduce_balance(self, user_id, amount):
        self.cur.execute("UPDATE user_data SET balance=balance-? WHERE user_id=?",(amount,user_id))
        self.conn.commit()
        self.conn.close()
        return

    def get_balance(self,user_id):
        db_data=self.cur.execute("SELECT balance FROM user_data WHERE user_id=?",(user_id,)).fetchone()
        self.conn.close()
        return db_data["balance"]


