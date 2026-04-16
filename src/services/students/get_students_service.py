from sqlalchemy.orm import Session

from src.models import Student


def get_students_service(db: Session, page: int = 1, page_size: int = 10,
                         school: str | None = None, search: str | None = None):
    try:
        q = db.query(Student)
        if school:
            q = q.filter(Student.school == school)
        if search:
            q = q.filter(Student.name.ilike(f"%{search}%"))

        total = q.count()
        items = (
            q.order_by(Student.id)
            .offset((page - 1) * page_size)
            .limit(page_size)
            .all()
        )
    except Exception as e:
        print(e)
        return False, 500, "Error fetching students"

    return True, 200, {"items": items, "total": total, "page": page, "page_size": page_size}
