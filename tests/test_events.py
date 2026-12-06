import pytest
from modules.events import EventFactory
def test_factory_creates_event():
    e=EventFactory.create(" Fest ","2026-12-20"); assert e.title=="Fest" and e.event_date=="2026-12-20"
def test_factory_rejects_blank_title():
    with pytest.raises(ValueError): EventFactory.create(" ","2026-12-20")
def test_event_persists(app):
    s=app.extensions["services"]["events"]; s.create("CSE Carnival","2026-12-20"); assert s.list_events()[0]["title"]=="CSE Carnival"
