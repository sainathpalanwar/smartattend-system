
from flask import Blueprint, session, redirect, url_for, request
from models import db, AcademicYear, Branch

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def admin_required():
    return (
        session.get("user_id") is not None
        and session.get("role") == "admin"
    )


@admin_bp.route("/")
def dashboard():
    if not admin_required():
        return redirect(url_for("home"))

    return """
    <h1>SmartAttend Admin Dashboard</h1>
    <h3>Welcome, Administrator!</h3>

    <h2>College Management</h2>
    <ul>
        <li><a href="/admin/years">Manage Academic Years</a></li>
        <li><a href="/admin/branches">Manage Branches</a></li>
    </ul>

    <a href="/logout">Logout</a>
    """


@admin_bp.route("/years", methods=["GET", "POST"])
def years():
    if not admin_required():
        return redirect(url_for("home"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if name and not AcademicYear.query.filter_by(name=name).first():
            db.session.add(AcademicYear(name=name))
            db.session.commit()

    records = AcademicYear.query.order_by(AcademicYear.id).all()

    html = """
    <h1>Academic Year Management</h1>
    <form method="POST">
        <input name="name" placeholder="Example: First" required>
        <button type="submit">Add Year</button>
    </form>
    <h3>Available Years</h3>
    <ul>
    """

    for record in records:
        html += f"<li>{record.name}</li>"

    return html + "</ul><a href='/admin/'>Back to Dashboard</a>"


@admin_bp.route("/branches", methods=["GET", "POST"])
def branches():
    if not admin_required():
        return redirect(url_for("home"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if name and not Branch.query.filter_by(name=name).first():
            db.session.add(Branch(name=name))
            db.session.commit()

    records = Branch.query.order_by(Branch.id).all()

    html = """
    <h1>Branch Management</h1>
    <form method="POST">
        <input name="name" placeholder="Branch name" required>
        <button type="submit">Add Branch</button>
    </form>
    <h3>Available Branches</h3>
    <ul>
    """

    for record in records:
        html += f"<li>{record.name}</li>"

    return html + "</ul><a href='/admin/'>Back to Dashboard</a>"
