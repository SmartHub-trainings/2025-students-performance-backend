from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session

from src.services.students import (
    get_students_service,
    get_student_by_id_service,
    create_student_service,
    update_student_service,
    delete_student_service,
)
from src.schemae.students_schema import StudentCreate, StudentUpdate
from src.database import get_db

from jose import jwt
from dotenv import load_dotenv
import os

load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

security = HTTPBearer()


def get_current_user(credentials=Depends(security)):
    token = str(credentials.credentials)
    user = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    return user


student_router = APIRouter(tags=["students"])


@student_router.get("")
def get_all_students_handler(
    page: int = 1,
    page_size: int = 10,
    school: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
    # user=Depends(get_current_user),
):
    is_success, status_code, result = get_students_service(db, page, page_size, school, search)
    if not is_success:
        return {"message": result, "status_code": status_code, "success": is_success}
    return {"message": "fetched students", "data": result, "status_code": status_code, "success": is_success}


@student_router.get("/{student_id}")
def get_student_handler(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    is_success, status_code, result = get_student_by_id_service(student_id, db)
    if not is_success:
        return {"message": result, "status_code": status_code, "success": is_success}
    return {"message": f"fetched student {student_id}", "data": result, "status_code": status_code, "success": is_success}


@student_router.post("")
def create_student_handler(
    payload: StudentCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    is_success, status_code, result = create_student_service(payload, int(user["sub"]), db)
    if not is_success:
        return {"message": result, "status_code": status_code, "success": is_success}
    return {"message": "Student created successfully", "data": result, "status_code": status_code, "success": is_success}


@student_router.patch("/{student_id}")
def update_student_handler(
    student_id: int,
    payload: StudentUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    is_success, status_code, result = update_student_service(student_id, payload, db)
    if not is_success:
        return {"message": result, "status_code": status_code, "success": is_success}
    return {"message": f"Student {student_id} updated", "data": result, "status_code": status_code, "success": is_success}


@student_router.delete("/{student_id}")
def delete_student_handler(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    is_success, status_code, result = delete_student_service(student_id, db)
    if not is_success:
        return {"message": result, "status_code": status_code, "success": is_success}
    return {"message": f"Student {student_id} deleted", "data": result, "status_code": status_code, "success": is_success}
