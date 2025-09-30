from flask import Flask, jsonify, request

app = Flask(__name__)

# Mock attendance endpoint
@app.route("/attendance/<int:user_id>")
def attendance(user_id):
    return jsonify({"percentage": 85})

# Mock results endpoint
@app.route("/results/<int:user_id>")
def results(user_id):
    return jsonify({"grades": ["A", "B+", "A-"]})

# Mock timetable endpoint
@app.route("/timetable/<int:user_id>")
def timetable(user_id):
    return jsonify({
        "Monday": ["Math", "Physics", "English"],
        "Tuesday": ["Chemistry", "Computer Science", "PE"]
    })

# Mock submit request endpoint
@app.route("/submit_request", methods=["POST"])
def submit_request():
    data = request.json
    return jsonify({"ticket_id": 101})

if __name__ == "__main__":
    app.run(debug=True)
