from datetime import datetime

from sqlalchemy.orm import Session
from src.schemae.students_schema import StudentCreate
from src.models import Student


def create_student_service(payload: StudentCreate, user_id: int, db: Session):
    try:
        created_at = datetime.now()
        data = payload.model_dump()
        student = Student(
            **data,
            owner=user_id,
            created_at=created_at,
            updated_at=created_at,
        )
        db.add(student)
        db.commit()
        db.refresh(student)
    except Exception as e:
        print(e)
        return False, 500, "Error creating student"

    return True, 201, student
