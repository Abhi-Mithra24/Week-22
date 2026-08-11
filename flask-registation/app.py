from flask import Flask, render_template, request
from werkzeug.security import generate_password_hash

app = Flask(__name__)

users = []


@app.route("/")
def home():
    return render_template("register.html")


@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]

    if any(user["email"] == email for user in users):
        return "Email already registered!"

    hashed_password = generate_password_hash(password)

    users.append({
        "username": username,
        "email": email,
        "password": hashed_password
    })

    return "Registration successful!"


if __name__ == "__main__":
    app.run(debug=True)
