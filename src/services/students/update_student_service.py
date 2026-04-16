from datetime import datetime

from sqlalchemy.orm import Session
from src.schemae.students_schema import StudentUpdate
from src.models import Student


def update_student_service(student_id: int, payload: StudentUpdate, db: Session):
    try:
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            return False, 404, f"Student {student_id} not found"

        data = payload.model_dump(exclude_unset=True)
        for key, value in data.items():
            setattr(student, key, value)
        student.updated_at = datetime.now()

        db.commit()
        db.refresh(student)
    except Exception as e:
        print(e)
        return False, 500, "Error updating student"

    return True, 200, student
