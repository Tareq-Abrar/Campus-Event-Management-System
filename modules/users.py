from modules.database import Database
class UserService:
    def __init__(self,db=None): self.db=db or Database(); self.db.initialize()
    def get_or_create(self,name):
        name=name.strip()
        if not name: raise ValueError("Student name is required.")
        with self.db.connect() as c:
            c.execute("INSERT OR IGNORE INTO users(name) VALUES (?)",(name,))
            return c.execute("SELECT id FROM users WHERE name=?",(name,)).fetchone()["id"]
