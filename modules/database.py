import sqlite3
class Database:
    """Singleton: one database gateway per database file path."""
    _instances={}
    def __new__(cls,path="campus_events.db"):
        if path not in cls._instances:
            obj=super().__new__(cls); obj.path=path; cls._instances[path]=obj
        return cls._instances[path]
    def connect(self):
        con=sqlite3.connect(self.path); con.row_factory=sqlite3.Row; return con
    def initialize(self):
        with self.connect() as con:
            con.execute("CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,event_date TEXT NOT NULL)")
            con.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT UNIQUE NOT NULL)")
            con.execute("CREATE TABLE IF NOT EXISTS registrations(id INTEGER PRIMARY KEY AUTOINCREMENT,user_id INTEGER NOT NULL,event_id INTEGER NOT NULL,UNIQUE(user_id,event_id))")
