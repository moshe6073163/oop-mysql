import mysql.connector

class DBManager:
    def __init__(self):
        self.config={
        "host":"localhost",
        "port":3306,
        "user":"root",
        "database":"test_db"
        }
        self._connection = None

    def connect(self):
        if self._connection:
            return self._connection
        self._connection = mysql.connector.connect(
            **self.config
        )
        return self._connection

    def disconnect(self):
        if self._connection and self._connection.is_connected():
            self._connection.close()
            self._connection = None

    def is_connect(self):
        return self._connection and self._connection.is_connected()

