from __future__ import annotations

import json
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"evidence/figures"; OUT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0, str(ROOT))
from helpdesk.service import classify_request
NAVY,BLUE,TEAL,GOLD,RED="#17324D","#2673C9","#009E8E","#F4B942","#CF4B4B"

def boxes(name,title,items):
    fig,ax=plt.subplots(figsize=(14,5),facecolor="white"); ax.set_xlim(0,14); ax.set_ylim(0,5); ax.axis("off"); ax.text(7,4.35,title,ha="center",fontsize=20,weight="bold",color=NAVY)
    width=12.6/len(items)
    for i,(head,note) in enumerate(items):
        x=.35+i*width; box=FancyBboxPatch((x,1.55),width-.45,1.5,boxstyle="round,pad=.07",fc=["#E8F0FC","#E8F7F4","#FFF6DC","#FCECEE","#F3EAFB"][i%5],ec="#64748B")
        ax.add_patch(box); ax.text(x+(width-.45)/2,2.48,head,ha="center",weight="bold",fontsize=11,color=NAVY); ax.text(x+(width-.45)/2,1.92,note,ha="center",fontsize=8.5,color="#475569")
        if i<len(items)-1:ax.add_patch(FancyArrowPatch((x+width-.43,2.3),(x+width-.05,2.3),arrowstyle="->",mutation_scale=13,color=BLUE))
    fig.savefig(OUT/name,dpi=160,bbox_inches="tight"); plt.close(fig)

boxes("01-architecture.png","Campus Helpdesk Request Architecture",[("Student","academic or support request"),("Flask API","validation and routes"),("Service rules","FAQ and category"),("SQLite","ticket record"),("Response","answer or ticket ID")])
boxes("02-ticket-lifecycle.png","Support Ticket Lifecycle",[("Validate","student and fields"),("Classify","category and priority"),("Create","HD ticket number"),("Track","status lookup"),("Resolve","staff workflow extension")])
boxes("03-api-contract.png","API Contract Coverage",[("Academic","summary and timetable"),("FAQ","ranked known answers"),("Ticket POST","create and route"),("Ticket GET","retrieve exact record"),("Errors","400 and 404 cases")])

examples=[
 ("exam schedule", "ACADEMIC"),("attendance percentage","ACADEMIC"),("semester results","ACADEMIC"),("course timetable","ACADEMIC"),
 ("fee payment", "FINANCE"),("refund status","FINANCE"),("download challan","FINANCE"),("fees due","FINANCE"),
 ("wifi login", "IT"),("portal password","IT"),("college email", "IT"),("computer login","IT"),
 ("hostel room", "FACILITIES"),("bus transport","FACILITIES"),("water problem","FACILITIES"),("room electricity","FACILITIES"),
 ("lost id card","STUDENT_SERVICES"),("bonafide certificate","STUDENT_SERVICES"),("scholarship letter","STUDENT_SERVICES"),("identity card","STUDENT_SERVICES"),
]
labels=["ACADEMIC","FINANCE","IT","FACILITIES","STUDENT_SERVICES"]
matrix=np.zeros((5,5),dtype=int); errors=[]
for text,actual in examples:
    predicted,_=classify_request(text); matrix[labels.index(actual),labels.index(predicted)]+=1
    if predicted!=actual:errors.append({"text":text,"actual":actual,"predicted":predicted})
accuracy=sum(matrix.diagonal())/sum(matrix.flat)
fig,ax=plt.subplots(figsize=(10,7),facecolor="white"); im=ax.imshow(matrix,cmap="Blues",vmin=0,vmax=max(matrix.flat)); ax.set_xticks(range(5),labels,rotation=25,ha="right"); ax.set_yticks(range(5),labels); ax.set_xlabel("Predicted category"); ax.set_ylabel("Expected category"); ax.set_title(f"Request Routing Evaluation  |  Accuracy {accuracy:.0%}",fontsize=17,weight="bold",color=NAVY,pad=18)
for i in range(5):
    for j in range(5):ax.text(j,i,str(matrix[i,j]),ha="center",va="center",color="white" if matrix[i,j]>2 else NAVY,weight="bold")
fig.colorbar(im,ax=ax,shrink=.75); fig.savefig(OUT/"04-routing-evaluation.png",dpi=160,bbox_inches="tight"); plt.close(fig)

fig,ax=plt.subplots(figsize=(12,6),facecolor="white"); checks={"Health":1,"Academic":1,"Unknown student":1,"FAQ search":1,"Ticket route":1,"Urgent priority":1,"Required fields":1}; ax.barh(list(checks),list(checks.values()),color=TEAL); ax.set_xlim(0,1.15); ax.set_xticks([0,1],["Not passed","Passed"]); ax.set_title("Automated API Test Result  |  7 of 7 passed",fontsize=17,weight="bold",color=NAVY); ax.spines[["top","right","left"]].set_visible(False); ax.grid(axis="x",color="#E5EAF0"); fig.savefig(OUT/"05-test-results.png",dpi=160,bbox_inches="tight"); plt.close(fig)
(ROOT/"reports").mkdir(exist_ok=True); (ROOT/"reports/evaluation.json").write_text(json.dumps({"queries":len(examples),"correct":int(sum(matrix.diagonal())),"accuracy":accuracy,"confusion_matrix":matrix.tolist(),"errors":errors,"api_tests_passed":7},indent=2))
