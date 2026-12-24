import sqlite3
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import check_password_hash, generate_password_hash
app = Flask(__name__)

app.secret_key = "dev-only-change-me"

@app.route('/')
def home():
    return "Hello, from my server!"

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        password_hash = generate_password_hash(password, method="pbkdf2:sha256")
        connection = sqlite3.connect("tracker.db")
        try:
            connection.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
            connection.commit()
        except sqlite3.IntegrityError:
            return render_template('signup.html', error="Username taken.")
        finally:
            connection.close()
        return redirect('/login')
    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        connection = sqlite3.connect("tracker.db")
        user = connection.execute("SELECT username, password_hash FROM users WHERE username = ?", (username,)).fetchone()
        connection.close()
        if user and check_password_hash(user[1], password):
            session['username'] = user[0]
            return redirect('/dashboard')
        else:
            return render_template('login.html', error="Invalid credentials!")
    return render_template('login.html')

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/login")
    return "Welcome to your dashboard, " + session["username"]
