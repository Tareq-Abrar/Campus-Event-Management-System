from modules.database import Database
class RegistrationService:
    def __init__(self,db=None,notifier=None): self.db=db or Database(); self.db.initialize(); self.notifier=notifier
    def register(self,user_id,event_id):
        with self.db.connect() as c:
            if c.execute("SELECT id FROM events WHERE id=?",(event_id,)).fetchone() is None: raise ValueError("Selected event does not exist.")
            try: c.execute("INSERT INTO registrations(user_id,event_id) VALUES (?,?)",(user_id,event_id))
            except Exception as e:
                if "UNIQUE constraint failed" in str(e): raise ValueError("This student is already registered for this event.") from e
                raise
        if self.notifier: self.notifier.notify(f"Student {user_id} registered for event {event_id}.")
