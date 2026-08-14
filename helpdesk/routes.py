from __future__ import annotations

from flask import Blueprint, request

from .db import get_db
from .service import classify_request, search_faq

api=Blueprint("api",__name__)

STUDENTS={
    "CSE22041":{"name":"Venu","attendance":87.4,"results":{"Machine Learning":"A","Cloud Computing":"A-","Software Engineering":"B+"}},
}
TIMETABLE={"Monday":["Machine Learning 09:00","Cloud Computing 11:00"],"Tuesday":["Software Engineering 10:00","AIML Lab 14:00"]}

@api.get("/students/<student_id>/academic-summary")
def academic_summary(student_id):
    student=STUDENTS.get(student_id)
    return (student,200) if student else ({"error":"Student not found"},404)

@api.get("/students/<student_id>/timetable")
def timetable(student_id):
    if student_id not in STUDENTS:return {"error":"Student not found"},404
    return {"student_id":student_id,"timetable":TIMETABLE}

@api.get("/faqs/search")
def faq_search():
    query=request.args.get("q","").strip()
    if len(query)<2:return {"error":"Enter at least two characters"},400
    return {"query":query,"matches":search_faq(query)}

@api.post("/tickets")
def create_ticket():
    data=request.get_json(silent=True) or {}
    required=("student_id","subject","description")
    missing=[field for field in required if not str(data.get(field,"")).strip()]
    if missing:return {"error":"Missing required fields","fields":missing},400
    if data["student_id"] not in STUDENTS:return {"error":"Student not found"},404
    category,priority=classify_request(f"{data['subject']} {data['description']}")
    db=get_db(); cursor=db.execute("INSERT INTO tickets(student_id,category,subject,description,priority) VALUES(?,?,?,?,?)",(data["student_id"],category,data["subject"].strip(),data["description"].strip(),priority)); db.commit()
    return {"ticket_id":f"HD-{cursor.lastrowid:05d}","category":category,"priority":priority,"status":"OPEN"},201

@api.get("/tickets/<ticket_id>")
def get_ticket(ticket_id):
    if not ticket_id.startswith("HD-"):return {"error":"Invalid ticket number"},400
    try: number=int(ticket_id[3:])
    except ValueError:return {"error":"Invalid ticket number"},400
    row=get_db().execute("SELECT * FROM tickets WHERE id=?",(number,)).fetchone()
    if not row:return {"error":"Ticket not found"},404
    result=dict(row); result["ticket_id"]=f"HD-{result.pop('id'):05d}"; return result

