import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)

app.secret_key = "safe_mitra_ai_secret_key"
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "safe_mitra.db")
def create_tables():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


create_tables()


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Registration Page
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        conn = sqlite3.connect("safe_mitra.db")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        try:
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, password)
            )
            conn.commit()
            conn.close()
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            conn.close()
            return "This email is already registered!"

    return render_template("register.html")

# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        print("LOGIN BUTTON CLICKED")   

        email = request.form.get("email")
        password = request.form.get("password")

        conn = sqlite3.connect("safe_mitra.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ? AND password = ?",
            (email, password)
        )

        user = cursor.fetchone()
        print("LOGIN RESULT:",user)
        conn.close()

        if user:
            session["email"] = email
            return redirect (url_for("dashboard"))
        else:
            return "Invalid Email or Password!"

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
def dashboard():
    # if "email" not in session:
    #     return redirect (url_for("login"))

    return render_template("dashboard.html")


# AI Detection Page
@app.route("/ai_detection")
def ai_detection():

    if "email" not in session:
        return redirect(url_for("login"))

    return render_template("ai_detection.html")


# Safety Tips Page
@app.route("/safety-tips")
def safety_tips():

    return render_template("safety_tips.html")


# Logout
@app.route("/logout")
def logout():

    session.clear()
    return redirect(url_for("home"))

@app.route("/emergency-contact",
 methods=["GET", "POST"])
def emergency_contact():
    if request.method == "POST":
        name = request.form.get("name")
        phone = request.form.get("phone")

        conn = sqlite3.connect("safe_mitra.db")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS emergency_contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL
            )
        """)

        conn.execute(
            "INSERT INTO emergency_contacts (name, phone) VALUES (?, ?)",
            (name, phone)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("emergency_contact"))

    return render_template("emergency_contact.html")

if __name__ == "__main__":
    app.run(debug=True)