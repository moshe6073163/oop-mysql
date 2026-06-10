from db_manager import DBManager
from config_logger import logger
class StudentsRepository:
    def __init__(self, db: DBManager):
        self.db = db
        
    def get_all(self):
        connection = self.db.connect()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("select * from students")
        res = cursor.fetchall()
        cursor.close()
        logger.info("get all students finish")
        return res