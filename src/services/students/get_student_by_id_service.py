from sqlalchemy.orm import Session

from src.models import Student


def get_student_by_id_service(student_id: int, db: Session):
    try:
        student = db.query(Student).filter(Student.id == student_id).first()
    except Exception as e:
        print(e)
        return False, 500, "Error fetching student"

    if not student:
        return False, 404, f"Student {student_id} not found"

    return True, 200, student
