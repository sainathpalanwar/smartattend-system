import os
from flask import Flask, render_template_string
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "temporary-development-key"
)

database_url = os.environ.get("DATABASE_URL")

if database_url:
    database_url = database_url.replace(
        "postgres://", "postgresql://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = (
    database_url or "sqlite:///smartattend.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>SmartAttend</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                font-family: Arial;
                background: #f1f5f9;
                text-align: center;
                padding: 40px 15px;
            }
            .container {
                background: white;
                max-width: 500px;
                margin: auto;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 15px #ddd;
            }
            h1 { color: #2563eb; }
            .role {
                display: block;
                background: #2563eb;
                color: white;
                padding: 15px;
                margin: 15px 0;
                border-radius: 8px;
                text-decoration: none;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>SmartAttend</h1>
            <h3>College Attendance Management System</h3>
            <p>Select your login type</p>
            <a class="role" href="/login/admin">Admin Login</a>
            <a class="role" href="/login/teacher">Teacher Login</a>
            <a class="role" href="/login/student">Student Login</a>
        </div>
    </body>
    </html>
    """)


@app.route("/login/<role>")
def login(role):
    if role not in ["admin", "teacher", "student"]:
        return "Invalid role", 404

    return f"{role.title()} Login - Coming Soon"


if __name__ == "__main__":
    app.run(debug=True)
