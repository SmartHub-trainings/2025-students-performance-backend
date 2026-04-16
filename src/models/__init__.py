from src.models.user_model import User
from src.models.student_model import Student

from src.database.config import Base, engine

Base.metadata.create_all(bind=engine)
