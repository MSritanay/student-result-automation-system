# backend/app/models.py

from sqlalchemy import Column, String, Integer, Float
from app.database import Base


class Student(Base):

    __tablename__ = "students"

    reg_no = Column(String(20), primary_key=True)
    student_name = Column(String(100))
    branch = Column(String(50))


class SemesterResult(Base):

    __tablename__ = "semester_results"

    id = Column(Integer, primary_key=True)

    reg_no = Column(String(20))
    student_name = Column(String(100))

    semester = Column(String(20))

    sgpa = Column(Float)
    cgpa = Column(Float)

    total_credits = Column(Integer)
    credits_secured = Column(Integer)


class SubjectResult(Base):

    __tablename__ = "subject_results"

    id = Column(Integer, primary_key=True)

    reg_no = Column(String(20))

    exam_month = Column(String(50))
    semester = Column(String(20))

    subject_code = Column(String(20))
    subject_name = Column(String(200))

    internal_marks = Column(String(10))
    external_marks = Column(String(10))
    total_marks = Column(String(10))

    grade = Column(String(5))
    grade_points = Column(Integer)

    result = Column(String(20))