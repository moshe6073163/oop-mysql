from database.DB import DBManager

class Students_repository:
    def __init__(self, db_manager: DBManager):
        self.db = db_manager
        
    def show_dbs(self):
        self.db.cursor.execute("show databases;")
        return self.db.cursor.fetchall()  
    def get_all(self):
        self.db.cursor.execute("select * from students;")
        return self.db.cursor.fetchall() 
    def init_repo(self):
        self.db.cursor.execute("create table if not exists students ();")
    
    def create(self, first_name: str, last_name: str, email: str | None, age: int | None):
        self.db.cursor.execute("""
                               insert into students (first_name, last_name, email, age) values(%s, %s, %s, %s);
                               """, (first_name, last_name, email, age))
        self.db._connection.commit()

