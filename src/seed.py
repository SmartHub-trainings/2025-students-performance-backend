"""Seed script for initial data (admin user, sample students).

Not yet implemented. Run with `uv run python -m src.seed` once filled in.
"""
from src.database.config import SessionLocal
from src import models  # noqa: F401  (ensures tables exist)


def seed_admin() -> None:
    # TODO: create the initial admin user
    pass


def seed_students() -> None:
    # TODO: load data/student-mat.csv and/or student-por.csv into the students table
    pass


def main() -> None:
    db = SessionLocal()
    try:
        seed_admin()
        seed_students()
    finally:
        db.close()


if __name__ == "__main__":
    main()
