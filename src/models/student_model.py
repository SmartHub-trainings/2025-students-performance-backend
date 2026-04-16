from src.database.config import Base
from sqlalchemy import Column, Integer, String, DateTime


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)

    # UCI student-performance schema
    school = Column(String(4), nullable=False)      # GP | MS
    sex = Column(String(1), nullable=False)         # F | M
    age = Column(Integer, nullable=False)
    address = Column(String(1), nullable=False)     # U | R
    famsize = Column(String(4), nullable=False)     # LE3 | GT3
    Pstatus = Column(String(1), nullable=False)     # T | A
    Medu = Column(Integer, nullable=False)
    Fedu = Column(Integer, nullable=False)
    Mjob = Column(String(16), nullable=False)
    Fjob = Column(String(16), nullable=False)
    reason = Column(String(16), nullable=False)
    guardian = Column(String(16), nullable=False)
    traveltime = Column(Integer, nullable=False)
    studytime = Column(Integer, nullable=False)
    failures = Column(Integer, nullable=False)
    schoolsup = Column(String(3), nullable=False)
    famsup = Column(String(3), nullable=False)
    paid = Column(String(3), nullable=False)
    activities = Column(String(3), nullable=False)
    nursery = Column(String(3), nullable=False)
    higher = Column(String(3), nullable=False)
    internet = Column(String(3), nullable=False)
    romantic = Column(String(3), nullable=False)
    famrel = Column(Integer, nullable=False)
    freetime = Column(Integer, nullable=False)
    goout = Column(Integer, nullable=False)
    Dalc = Column(Integer, nullable=False)
    Walc = Column(Integer, nullable=False)
    health = Column(Integer, nullable=False)
    absences = Column(Integer, nullable=False)
    G1 = Column(Integer, nullable=False)
    G2 = Column(Integer, nullable=False)
    G3 = Column(Integer, nullable=False)

    owner = Column(Integer, nullable=False)  # user id who created the record
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
