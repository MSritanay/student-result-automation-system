# backend/app/schemas.py

from pydantic import BaseModel


class StudentResponse(BaseModel):

    reg_no: str
    student_name: str
    branch: str

    class Config:
        from_attributes = True