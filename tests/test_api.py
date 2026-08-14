import pytest
from helpdesk import create_app

@pytest.fixture()
def client(tmp_path):
    app=create_app({"TESTING":True,"DATABASE":str(tmp_path/"test.sqlite")})
    return app.test_client()

def test_health(client):
    assert client.get("/health").get_json()["status"]=="ok"

def test_academic_summary(client):
    response=client.get("/api/students/CSE22041/academic-summary")
    assert response.status_code==200 and response.get_json()["attendance"]==87.4

def test_unknown_student(client):
    assert client.get("/api/students/UNKNOWN/timetable").status_code==404

def test_faq_search(client):
    data=client.get("/api/faqs/search?q=exam%20schedule").get_json()
    assert data["matches"][0]["id"]=="exams"

def test_ticket_routing_and_lookup(client):
    created=client.post("/api/tickets",json={"student_id":"CSE22041","subject":"WiFi login problem","description":"Portal password is not working"})
    assert created.status_code==201 and created.get_json()["category"]=="IT"
    ticket=client.get(f"/api/tickets/{created.get_json()['ticket_id']}").get_json()
    assert ticket["status"]=="OPEN" and ticket["priority"]=="NORMAL"

def test_urgent_priority(client):
    data=client.post("/api/tickets",json={"student_id":"CSE22041","subject":"Urgent hostel issue","description":"Room is unsafe"}).get_json()
    assert data["category"]=="FACILITIES" and data["priority"]=="HIGH"

def test_required_fields(client):
    response=client.post("/api/tickets",json={"student_id":"CSE22041"})
    assert response.status_code==400 and set(response.get_json()["fields"])=={"subject","description"}

