from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os


from src.routes import authentication_routes, students_routes
from src import models  # noqa: F401  (triggers Base.metadata.create_all)


load_dotenv()
VERSION = os.getenv("APP_VERSION")


app = FastAPI(version=VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CORS==> Crosss Origin Resource Sharing


@app.get("/health")
def read_root():
    return {"message": "App is running just fine", "version": VERSION}


app.include_router(authentication_routes.auth_router, prefix="/auth")
app.include_router(students_routes.student_router, prefix="/students")
