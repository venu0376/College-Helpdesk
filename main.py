# ------------------ College HelpDesk Bot (API Version) ------------------
# This version calls the local mock API running at http://127.0.0.1:5000

import requests

# ------------------ API Functions ------------------

def get_attendance(user_id):
    url = f"http://127.0.0.1:5000/attendance/{user_id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return f"Your attendance is {data['percentage']}%"
    except Exception as e:
        return f"Error fetching attendance: {e}"

def get_results(user_id):
    url = f"http://127.0.0.1:5000/results/{user_id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        grades = ", ".join(data["grades"])
        return f"Your results: {grades}"
    except Exception as e:
        return f"Error fetching results: {e}"

def get_timetable(user_id):
    url = f"http://127.0.0.1:5000/timetable/{user_id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        timetable_str = "\n".join([f"{day}: {', '.join(subjects)}" for day, subjects in data.items()])
        return f"Your timetable:\n{timetable_str}"
    except Exception as e:
        return f"Error fetching timetable: {e}"

def submit_request(user_id, request_text):
    url = "http://127.0.0.1:5000/submit_request"
    payload = {
        "user_id": user_id,
        "request": request_text
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return f"Request submitted successfully! Ticket ID: {data['ticket_id']}"
    except Exception as e:
        return f"Error submitting request: {e}"

# ------------------ Main Bot ------------------

def main():
    print("College HelpDesk Bot is running! Type 'exit' to quit.\n")
    user_id = 123  # default user ID

    while True:
        user_input = input("You: ").strip()
        user_input_lower = user_input.lower()

        if "attendance" in user_input_lower:
            print("Bot:", get_attendance(user_id))

        elif "results" in user_input_lower or "grades" in user_input_lower:
            print("Bot:", get_results(user_id))

        elif "timetable" in user_input_lower or "schedule" in user_input_lower:
            print("Bot:", get_timetable(user_id))

        elif ("submit" in user_input_lower and "request" in user_input_lower) or "help" in user_input_lower:
            request_text = input("Enter your request: ").strip()
            if request_text:
                print("Bot:", submit_request(user_id, request_text))
            else:
                print("Bot: No request entered.")

        elif user_input_lower in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I didn't understand that. You can ask about attendance, results, timetable, or submit a request.")

if __name__ == "__main__":
    main()
