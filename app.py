
import os
from flask import Flask, render_template_string
from werkzeug.security import generate_password_hash
from models import db, User

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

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


def initialize_database():
    with app.app_context():
        db.create_all()

        admin = User.query.filter_by(
            username="admin"
        ).first()

        initial_password = os.environ.get(
            "ADMIN_INITIAL_PASSWORD"
        )

        if not admin and initial_password:
            admin = User(
                username="admin",
                password_hash=generate_password_hash(
                    initial_password
                ),
                role="admin"
            )
            db.session.add(admin)
            db.session.commit()


initialize_database()


@app.route("/")
def home():
    return render_template_string("""
    <h1>SmartAttend</h1>
    <h2>College Attendance Management System</h2>
    <p>Admin | Teacher | Student</p>
    """)


if __name__ == "__main__":
    app.run()
