from dataclasses import dataclass
from modules.database import Database
@dataclass
class Event: title:str; event_date:str
class EventFactory:
    """Factory: centralizes validation and Event object creation."""
    @staticmethod
    def create(title,event_date):
        title=title.strip(); event_date=event_date.strip()
        if not title: raise ValueError("Event title is required.")
        if not event_date: raise ValueError("Event date is required.")
        return Event(title,event_date)
class EventService:
    def __init__(self,db=None): self.db=db or Database(); self.db.initialize()
    def create(self,title,event_date):
        e=EventFactory.create(title,event_date)
        with self.db.connect() as c: c.execute("INSERT INTO events(title,event_date) VALUES (?,?)",(e.title,e.event_date))
    def list_events(self):
        with self.db.connect() as c: rows=c.execute("SELECT e.id,e.title,e.event_date,COUNT(r.id) registrations FROM events e LEFT JOIN registrations r ON e.id=r.event_id GROUP BY e.id ORDER BY e.id DESC").fetchall()
        return [dict(x) for x in rows]
