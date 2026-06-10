from fastapi import FastAPI, HTTPException
from routes.items import router as items_router
from routes.users import router as users_router
from db_manager import DBManager
from repositories.students import StudentsRepository

app = FastAPI()
app.include_router(items_router)
app.include_router(users_router)

db = DBManager()
db = DBManager()

student_repo = StudentsRepository(db)
print(student_repo.get_all())
