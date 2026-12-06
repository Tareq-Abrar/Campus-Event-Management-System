from modules.database import Database
class ReportService:
    def __init__(self,db=None): self.db=db or Database(); self.db.initialize()
    def summary(self):
        with self.db.connect() as c:
            return {"events":c.execute("SELECT COUNT(*) FROM events").fetchone()[0],"users":c.execute("SELECT COUNT(*) FROM users").fetchone()[0],"registrations":c.execute("SELECT COUNT(*) FROM registrations").fetchone()[0]}
