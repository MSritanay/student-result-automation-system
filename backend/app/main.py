# backend/app/main.py

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud

app = FastAPI(
    title="Results Automation API"
)


@app.get("/")
def home():

    return {
        "message": "Results Automation Backend Running"
    }


@app.get("/students")
def get_students(
    db: Session = Depends(get_db)
):

    return crud.get_all_students(db)


@app.get("/student/{reg_no}")
def get_student(
    reg_no: str,
    db: Session = Depends(get_db)
):

    student = crud.get_student(db, reg_no)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

@app.get("/student/{reg_no}/complete-result")
def complete_result(
    reg_no: str,
    db: Session = Depends(get_db)
):

    student = crud.get_student(db, reg_no)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    semester_results = crud.get_semester_results(
        db,
        reg_no
    )

    subject_results = crud.get_subject_results(
        db,
        reg_no
    )

    return {
        "student": student,
        "semester_results": semester_results,
        "subject_results": subject_results
    }

@app.get("/statistics")
def statistics(
    db: Session = Depends(get_db)
):

    return crud.get_statistics(db)

@app.get("/search")
def search_student(
    name: str,
    db: Session = Depends(get_db)
):

    return crud.search_students(db, name)