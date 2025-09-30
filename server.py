from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample data
timetable = {
    "Monday": ["Math", "Physics", "English"],
    "Tuesday": ["Chemistry", "Computer Science", "PE"]
}

results = {
    "Math": "A",
    "Physics": "B+",
    "English": "A-",
    "Chemistry": "B",
    "Computer Science": "A",
    "PE": "A+"
}

# Store requests
requests_db = []
ticket_counter = 100

# Routes
@app.route("/timetable", methods=["GET"])
def get_timetable():
    return jsonify(timetable)

@app.route("/results", methods=["GET"])
def get_results():
    return jsonify(results)

@app.route("/submit_request", methods=["POST"])
def submit_request():
    global ticket_counter
    data = request.json
    ticket_counter += 1
    ticket = {"id": ticket_counter, "request": data.get("request")}
    requests_db.append(ticket)
    return jsonify({"status": "success", "ticket_id": ticket_counter})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
