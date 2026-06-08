import mysql.connector



class DBManager:
    def __init__(self, config: dict={
    "host":"127.0.0.1",
    "port":3306,
    "user":"root",
    "password":"",
    "database":"test_db"
    }):
        self.config = config
        self._connection = None
        self.cursor = None
    def connect(self):
        self._connection = mysql.connector.connect(
            **self.config
        )
        self.cursor = self._connection.cursor(dictionary=True)
    def disconnect(self):
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self.cursor.close()