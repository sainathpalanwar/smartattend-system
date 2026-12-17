from flask import Blueprint, session, redirect, url_for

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
    <h1>SmartAttend - Admin Dashboard</h1>
    <h3>Welcome, Administrator!</h3>

    <h2>Manage College</h2>
    <ul>
        <li>Academic Years</li>
        <li>Branches</li>
        <li>Divisions</li>
        <li>Subjects</li>
        <li>Teachers</li>
        <li>Students</li>
        <li>Attendance Reports</li>
    </ul>

    <a href="/logout">Logout</a>
    """
