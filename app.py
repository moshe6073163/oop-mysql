from database.DB import DBManager
from database.Students_repository import Students_repository as sr

db = DBManager()
db.connect()
students_repo = sr(db)
students = students_repo.get_all()
print(students)