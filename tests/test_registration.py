def test_student_registers(client):
    client.post("/events",data={"title":"Tech Fest","date":"2026-12-21"}); r=client.post("/events/1/register",data={"student_name":"Test Student"},follow_redirects=True); assert b"Registration successful" in r.data
def test_duplicate_registration_rejected(client):
    client.post("/events",data={"title":"Tech Fest","date":"2026-12-21"}); client.post("/events/1/register",data={"student_name":"Test Student"}); r=client.post("/events/1/register",data={"student_name":"Test Student"},follow_redirects=True); assert b"already registered" in r.data
def test_missing_event_rejected(client):
    r=client.post("/events/999/register",data={"student_name":"Test Student"},follow_redirects=True); assert b"does not exist" in r.data
