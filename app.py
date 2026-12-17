
import os

from flask import (
    Flask, request, redirect, url_for,
    session, render_template_string
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from models import db, User
from admin import admin_bp


app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY environment variable is missing")

database_url = os.environ.get("DATABASE_URL")

if database_url:
    database_url = database_url.replace(
        "postgres://", "postgresql://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = (
    database_url or "sqlite:///smartattend.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(admin_bp)


# DATABASE INITIALIZATION
def initialize_database():
    with app.app_context():
        db.create_all()

        admin = User.query.filter_by(username="admin").first()

        initial_password = os.environ.get(
            "ADMIN_INITIAL_PASSWORD"
        )

        if not admin and initial_password:
            admin = User(
                username="admin",
                password_hash=generate_password_hash(
                    initial_password
                ),
                role="admin",
                is_active=True
            )

            db.session.add(admin)
            db.session.commit()


initialize_database()


# HOME PAGE
@app.route("/")
def home():

    return render_template_string("""
<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>SmartAttend | College Attendance System</title>

<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f4f7fc;
    color: #172554;
}

nav {
    background: white;
    padding: 20px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 2px 12px #00000010;
}

.logo {
    font-size: 25px;
    font-weight: bold;
    color: #2563eb;
}

.nav-text {
    color: #64748b;
    font-size: 14px;
}

.hero {
    background: linear-gradient(120deg, #102b65, #2563eb);
    color: white;
    padding: 85px 20px;
    text-align: center;
}

.hero-tag {
    display: inline-block;
    background: #ffffff25;
    padding: 9px 18px;
    border-radius: 30px;
    margin-bottom: 22px;
    font-size: 13px;
}

.hero h1 {
    font-size: 44px;
    margin-bottom: 18px;
}

.hero p {
    max-width: 650px;
    margin: auto;
    line-height: 1.8;
    color: #dbeafe;
}

.container {
    max-width: 1100px;
    margin: -35px auto 60px;
    padding: 0 20px;
    position: relative;
}

.section-title {
    text-align: center;
    margin: 55px 0 28px;
}

.section-title h2 {
    font-size: 28px;
    margin-bottom: 10px;
}

.section-title p {
    color: #64748b;
}

.cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
}

.card {
    background: white;
    padding: 32px 23px;
    border-radius: 17px;
    text-align: center;
    box-shadow: 0 8px 25px #0f172a10;
    border: 1px solid #e8eef8;
    transition: 0.2s;
}

.card:hover {
    transform: translateY(-5px);
}

.icon {
    font-size: 42px;
    margin-bottom: 18px;
}

.card h3 {
    font-size: 21px;
    margin-bottom: 13px;
}

.card p {
    color: #64748b;
    font-size: 14px;
    line-height: 1.7;
    min-height: 70px;
}

.btn {
    display: block;
    margin-top: 20px;
    padding: 14px;
    border-radius: 9px;
    background: #2563eb;
    color: white;
    text-decoration: none;
    font-weight: bold;
}

.btn:hover {
    background: #1d4ed8;
}

.features {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.feature {
    background: white;
    padding: 25px;
    border-radius: 13px;
    text-align: center;
    border: 1px solid #e8eef8;
}

.feature h4 {
    margin-bottom: 12px;
}

.feature p {
    color: #64748b;
    font-size: 14px;
    line-height: 1.6;
}

footer {
    background: #102b65;
    color: #cbd5e1;
    text-align: center;
    padding: 27px;
    font-size: 13px;
}

@media(max-width: 700px) {

    .hero h1 {
        font-size: 32px;
    }

    .cards, .features {
        grid-template-columns: 1fr;
    }

    .container {
        margin-top: -20px;
    }

    nav {
        padding: 17px 5%;
    }

    .nav-text {
        font-size: 11px;
    }
}

</style>
</head>

<body>

<nav>
    <div class="logo">SmartAttend.</div>
    <div class="nav-text">College Attendance System</div>
</nav>

<section class="hero">

    <div class="hero-tag">
        SMART COLLEGE MANAGEMENT
    </div>

    <h1>Welcome to SmartAttend</h1>

    <p>
        A smarter way to manage college attendance.
        Track, manage and monitor attendance through
        one simple and secure platform.
    </p>

</section>

<main class="container">

    <div class="section-title">
        <h2>Choose Your Portal</h2>
        <p>Login to access your personalized dashboard</p>
    </div>

    <div class="cards">

        <div class="card">
            <div class="icon">🛡️</div>
            <h3>Administrator</h3>

            <p>
                Manage students, teachers, academic years,
                branches, divisions and subjects.
            </p>

            <a class="btn" href="/login/admin">
                Admin Login →
            </a>
        </div>

        <div class="card">
            <div class="icon">👨‍🏫</div>
            <h3>Teacher</h3>

            <p>
                Access assigned classes, mark daily attendance
                and manage student records.
            </p>

            <a class="btn" href="/login/teacher">
                Teacher Login →
            </a>
        </div>

        <div class="card">
            <div class="icon">🎓</div>
            <h3>Student</h3>

            <p>
                View your attendance percentage,
                subject-wise records and history.
            </p>

            <a class="btn" href="/login/student">
                Student Login →
            </a>
        </div>

    </div>

    <div class="section-title">
        <h2>Everything in One Place</h2>
        <p>Designed for efficient attendance management</p>
    </div>

    <div class="features">

        <div class="feature">
            <h4>📊 Attendance Tracking</h4>
            <p>Present, Absent and Leave records.</p>
        </div>

        <div class="feature">
            <h4>🏫 Academic Management</h4>
            <p>Years, branches, divisions and subjects.</p>
        </div>

        <div class="feature">
            <h4>📈 Attendance Reports</h4>
            <p>Monitor student attendance and performance.</p>
        </div>

    </div>

</main>

<footer>
    © 2026 SmartAttend | College Attendance Management System
</footer>

</body>
</html>
""")


# LOGIN
@app.route("/login/<role>", methods=["GET", "POST"])
def login(role):

    if role not in ["admin", "teacher", "student"]:
        return "Invalid role", 404

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(
            username=username,
            role=role,
            is_active=True
        ).first()

        if user and check_password_hash(
            user.password_hash, password
        ):

            session.clear()
            session["user_id"] = user.id
            session["role"] = user.role

            if role == "admin":
                return redirect(url_for("admin.dashboard"))

            return redirect(url_for("dashboard"))

        return render_template_string("""
            <h3>Invalid User ID or Password</h3>
            <a href="/login/{{ role }}">Try Again</a>
        """, role=role), 401

    return render_template_string("""
        <h2>{{ role.title() }} Login</h2>

        <form method="POST">
            <input
                name="username"
                placeholder="User ID"
                required
            >
            <br><br>

            <input
                name="password"
                type="password"
                placeholder="Password"
                required
            >
            <br><br>

            <button type="submit">Login</button>
        </form>

        <br>
        <a href="/">Back to Home</a>
    """, role=role)


# TEACHER AND STUDENT PLACEHOLDER
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("home"))

    return """
        <h1>SmartAttend Dashboard</h1>
        <p>Your role dashboard is under development.</p>
        <a href="/logout">Logout</a>
    """


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run()

