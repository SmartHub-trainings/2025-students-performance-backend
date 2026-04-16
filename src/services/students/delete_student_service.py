from sqlalchemy.orm import Session

from src.models import Student


def delete_student_service(student_id: int, db: Session):
    try:
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            return False, 404, f"Student {student_id} not found"

        db.delete(student)
        db.commit()
    except Exception as e:
        print(e)
        return False, 500, "Error deleting student"

    return True, 200, {"id": student_id}
