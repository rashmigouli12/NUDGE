
from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "nudge_demo_secret_change_later"

# Database connection
def get_db():
    conn = sqlite3.connect("nudge.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create users table
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # Auction products table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS auctions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            description TEXT,
            image TEXT,
            starting_price REAL NOT NULL,
            current_bid REAL NOT NULL,
            seller_id INTEGER NOT NULL,
            end_time TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            winner_id INTEGER,
            FOREIGN KEY (seller_id) REFERENCES users(id),
            FOREIGN KEY (winner_id) REFERENCES users(id)
        )
    """)

    # Bidding history table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS bids (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            auction_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            bid_amount REAL NOT NULL,
            bid_time TEXT NOT NULL,
            FOREIGN KEY (auction_id) REFERENCES auctions(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()

create_table()
create_table()


@app.route("/")
def home():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("index.html")


@app.route("/deals")
def deals():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("deals.html")


@app.route("/bidri")
def bidri():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("bidri.html")

# BIDRI AUCTION PAGE
@app.route("/auctions")
def auctions():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    auction_list = conn.execute("""
        SELECT auctions.*, users.name AS seller_name
        FROM auctions
        JOIN users ON auctions.seller_id = users.id
        WHERE auctions.status = 'active'
        ORDER BY auctions.id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "auctions.html",
        auctions=auction_list
    )

# ADD AUCTION ROUTE
@app.route("/add-auction", methods=["GET", "POST"])
def add_auction():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        product_name = request.form.get("product_name", "").strip()
        description = request.form.get("description", "").strip()
        image = request.form.get("image", "").strip()
        starting_price = request.form.get("starting_price", "").strip()
        end_time = request.form.get("end_time", "").strip()

        if not product_name or not starting_price or not end_time:
            flash("Please fill all required fields.", "error")
            return redirect(url_for("add_auction"))

        try:
            starting_price = float(starting_price)
            if starting_price <= 0:
                raise ValueError
        except ValueError:
            flash("Enter a valid starting price.", "error")
            return redirect(url_for("add_auction"))

        conn = get_db()
        conn.execute("""
            INSERT INTO auctions
            (product_name, description, image, starting_price,
             current_bid, seller_id, end_time)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (product_name, description, image, starting_price,
              starting_price, session["user_id"], end_time))

        conn.commit()
        conn.close()

        flash("Your auction has been added successfully!", "success")
        return redirect(url_for("auctions"))

    return render_template("add_auction.html")




# SIGN UP
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        if not name or not email or len(password) < 8:
            flash("Enter all details. Password must be at least 8 characters.")
            return redirect(url_for("signup"))

        conn = get_db()

        try:
            hashed_password = generate_password_hash(password)

            conn.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password)
            )
            conn.commit()

            flash("Account created! Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("This email is already registered.")

        finally:
            conn.close()

    return render_template("auth.html", page="signup")


# LOGIN

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip().lower()
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect(url_for("home"))

        flash("Incorrect email or password.")

    return render_template("auth.html", page="login")



# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
