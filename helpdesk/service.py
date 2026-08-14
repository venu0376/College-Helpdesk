from __future__ import annotations

FAQS = [
    {"id":"fees","title":"Fee payment","answer":"Open the student portal, choose Finance and download the current fee challan.","keywords":{"fee","fees","payment","challan"}},
    {"id":"attendance","title":"Attendance","answer":"Attendance is updated by faculty after each class and is available in the Academic section.","keywords":{"attendance","present","percentage"}},
    {"id":"exams","title":"Exam schedule","answer":"The examination timetable is published in Notices and in the Academic calendar.","keywords":{"exam","exams","schedule","timetable"}},
    {"id":"results","title":"Results","answer":"Semester results are available in the Results section after the examination branch publishes them.","keywords":{"result","results","grade","marks"}},
    {"id":"id-card","title":"Identity card","answer":"Report a lost identity card to Student Services and create an ID Card ticket.","keywords":{"id","card","identity","lost"}},
    {"id":"hostel","title":"Hostel support","answer":"Hostel maintenance and room requests are handled by the Hostel Office.","keywords":{"hostel","room","mess"}},
]

CATEGORY_TERMS={
    "ACADEMIC":{"attendance","result","results","exam","course","timetable","grade"},
    "FINANCE":{"fee","fees","payment","refund","challan"},
    "IT":{"wifi","password","portal","login","email","computer"},
    "FACILITIES":{"hostel","room","bus","transport","water","electricity"},
    "STUDENT_SERVICES":{"id","card","certificate","scholarship","letter"},
}

def normalise(text):
    return {word.strip(".,?!:;").lower() for word in text.split()}

def search_faq(query):
    words=normalise(query)
    ranked=sorted(((len(words & faq["keywords"]),faq) for faq in FAQS),key=lambda item:item[0],reverse=True)
    return [{k:v for k,v in faq.items() if k!="keywords"} for score,faq in ranked if score>0][:3]

def classify_request(text):
    words=normalise(text)
    scored=[(len(words & terms),category) for category,terms in CATEGORY_TERMS.items()]
    score,category=max(scored)
    if score==0: category="GENERAL"
    priority="HIGH" if words & {"urgent","blocked","unsafe","harassment","emergency"} else "NORMAL"
    return category,priority

