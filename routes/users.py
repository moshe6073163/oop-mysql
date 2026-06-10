from fastapi import APIRouter
from repositories.students import StudentsRepository
from db_manager import DBManager
db = DBManager()

student_repo = StudentsRepository(db)
router = APIRouter(prefix="/students")

@router.get("/")
def get_all_users():
    return student_repo.get_all()
