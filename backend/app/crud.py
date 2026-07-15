# backend/app/crud.py

from sqlalchemy.orm import Session

from app.models import (
    Student,
    SemesterResult,
    SubjectResult
)


def get_student(db: Session, reg_no: str):

    return (
        db.query(Student)
        .filter(Student.reg_no == reg_no)
        .first()
    )


def get_all_students(db: Session):

    return db.query(Student).all()

def get_semester_results(db, reg_no):

    return (
        db.query(SemesterResult)
        .filter(SemesterResult.reg_no == reg_no)
        .all()
    )


def get_subject_results(db, reg_no):

    return (
        db.query(SubjectResult)
        .filter(SubjectResult.reg_no == reg_no)
        .all()
    )

def get_statistics(db):

    return {
        "total_students": db.query(Student).count(),
        "total_semester_records": db.query(SemesterResult).count(),
        "total_subject_records": db.query(SubjectResult).count()
    }

def search_students(db, name):

    return (
        db.query(Student)
        .filter(Student.student_name.ilike(f"%{name}%"))
        .all()
    )