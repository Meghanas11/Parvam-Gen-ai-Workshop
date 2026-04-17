from flask import Flask, render_template, request, redirect, session, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"


# ---------- Database ----------
def get_db():
    return sqlite3.connect("database.db")


def init_db():
    db = get_db()
    db.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    db.execute("""CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY,
                    user_id INTEGER,
                    amount REAL,
                    category TEXT,
                    date TEXT
                )""")
    db.commit()


init_db()


# ---------- Auth ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        db = get_db()
        result = db.execute("SELECT * FROM users WHERE username=? AND password=?", (user, pwd)).fetchone()

        if result:
            session["user_id"] = result[0]
            flash("Logged in successfully.", "success")
            return redirect("/dashboard")
        else:
            flash("Invalid username or password.", "danger")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        db = get_db()
        db.execute("INSERT INTO users (username, password) VALUES (?, ?)", (user, pwd))
        db.commit()

    flash("Registration successful. Please log in.", "success")
    return redirect("/")

    return render_template("register.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ---------- Dashboard ----------
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("Please log in to access the dashboard.", "warning")
        return redirect("/")

    db = get_db()
    expenses = db.execute("SELECT * FROM expenses WHERE user_id=?", (session["user_id"],)).fetchall()

    total = sum([e[2] for e in expenses])

    return render_template("dashboard.html", expenses=expenses, total=total)


# ---------- Add ----------
@app.route("/add", methods=["GET", "POST"])
def add():
    if "user_id" not in session:
        flash("Please log in to add expenses.", "warning")
        return redirect("/")

    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        date = request.form["date"]

        db = get_db()
        db.execute(
            "INSERT INTO expenses (user_id, amount, category, date) VALUES (?, ?, ?, ?)",
            (session["user_id"], amount, category, date)
        )
        db.commit()

        return redirect("/dashboard")

    return render_template("add.html")


# ---------- Edit ----------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()

    if "user_id" not in session:
        flash("Please log in to edit expenses.", "warning")
        return redirect("/")

    if request.method == "POST":
        amount = request.form["amount"]
        category = request.form["category"]
        date = request.form["date"]

        db.execute(
            "UPDATE expenses SET amount=?, category=?, date=? WHERE id=?",
            (amount, category, date, id)
        )
        db.commit()
        return redirect("/dashboard")

    expense = db.execute("SELECT * FROM expenses WHERE id=?", (id,)).fetchone()
    return render_template("edit.html", expense=expense)


# ---------- Delete ----------
@app.route("/delete/<int:id>")
def delete(id):
    if "user_id" not in session:
        flash("Please log in to delete expenses.", "warning")
        return redirect("/")
    db = get_db()
    db.execute("DELETE FROM expenses WHERE id=?", (id,))
    db.commit()
    return redirect("/dashboard")


if __name__ == "__main__":
    app.run(debug=True)