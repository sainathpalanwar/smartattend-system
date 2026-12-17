
from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()


# User Login Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)


# Academic Year Model
class AcademicYear(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), unique=True, nullable=False)


# Branch Model
class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)


# Division Model
class Division(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(10), nullable=False)

    academic_year_id = db.Column(
        db.Integer,
        db.ForeignKey("academic_year.id"),
        nullable=False
    )

    branch_id = db.Column(
        db.Integer,
        db.ForeignKey("branch.id"),
        nullable=False
    )


# Teacher Model
class Teacher(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        unique=True,
        nullable=False
    )

    full_name = db.Column(db.String(120), nullable=False)
    employee_id = db.Column(db.String(50), unique=True)


# Student Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        unique=True,
        nullable=False
    )

    full_name = db.Column(db.String(120), nullable=False)
    roll_number = db.Column(db.String(30), nullable=False)

    division_id = db.Column(
        db.Integer,
        db.ForeignKey("division.id"),
        nullable=False
    )


# Subject Model
class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_name = db.Column(db.String(120), nullable=False)
    subject_code = db.Column(db.String(30), unique=True)


# Class Subject Model
class ClassSubject(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    division_id = db.Column(
        db.Integer,
        db.ForeignKey("division.id"),
        nullable=False
    )

    subject_id = db.Column(
        db.Integer,
        db.ForeignKey("subject.id"),
        nullable=False
    )


# Teacher Assignment Model
class TeacherAssignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    teacher_id = db.Column(
        db.Integer,
        db.ForeignKey("teacher.id"),
        nullable=False
    )

    class_subject_id = db.Column(
        db.Integer,
        db.ForeignKey("class_subject.id"),
        nullable=False
    )


# Attendance Model
class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("student.id"),
        nullable=False
    )

    teacher_assignment_id = db.Column(
        db.Integer,
        db.ForeignKey("teacher_assignment.id"),
        nullable=False
    )

    attendance_date = db.Column(
        db.Date,
        default=date.today,
        nullable=False
    )

    status = db.Column(db.String(10), nullable=False)

    __table_args__ = (
        db.UniqueConstraint(
            "student_id",
            "teacher_assignment_id",
            "attendance_date",
            name="unique_student_attendance"
        ),
        db.CheckConstraint(
            "status IN ('Present', 'Absent', 'Leave')",
            name="valid_attendance_status"
        )
    )
