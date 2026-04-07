from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "fitness_secret"


def get_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="fitness_tracker"
    )
    return conn


# LOGIN PAGE
@app.route("/")
def login():
    return render_template("login.html")


# SIGNUP
@app.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username,email,password) VALUES (%s,%s,%s)",
            (username,email,password)
        )

        conn.commit()
        cursor.close()
        conn.close()

        session["user"] = email

        return redirect("/dashboard")

    return render_template("signup.html")


# LOGIN CHECK
@app.route("/login", methods=["POST"])
def check_login():

    email = request.form["email"]
    password = request.form["password"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email,password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        session["user"] = email
        return redirect("/dashboard")
    else:
        return render_template("login.html", error="Wrong email or password")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM activities WHERE user_email=%s",
        (session["user"],)
    )

    activities = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("dashboard.html", activities=activities)


# ADD ACTIVITY
@app.route("/add_activity", methods=["POST"])
def add_activity():

    activity = request.form["activity"]
    weight = request.form["weight"]
    calories = request.form["calories"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO activities (activity,weight,calories,user_email) VALUES (%s,%s,%s,%s)",
        (activity,weight,calories,session["user"])
    )

    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/dashboard")


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)