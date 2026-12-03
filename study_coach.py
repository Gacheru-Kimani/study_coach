import json
def average(num):
    return sum(num)/ len(num)

def feedback(avg):
    if avg >= 2:
        return "Great consistency!"
    elif avg >= 1:
        return "Decent, push a bit more."
    else:
        return "Let's build a habit."

try:
    with open("sessions.json") as f:
        sessions = json.load(f)
except (FileNotFoundError, json.JSONDecodeError): 
    sessions = []

day = len(sessions)
name = input("Name: ")

while True:
    hrs = input("Hours studied (or 'q' to quit): ")
    if hrs == "q":
        break
    try:
        hours = float(hrs)
    except ValueError:
        print("Please enter a number.")
        continue
    
    topic = input("Topic: ")
    day += 1
    session = {"day" : day, "hours" : hours, "topic" : topic}
    sessions.append(session)

with open("sessions.json","w") as f:
    json.dump(sessions, f, indent=2)

if len(sessions) == 0:
    print("No data entered.")

else:
    hours_list = []
    for s in sessions:
        hours_list.append(s["hours"])
    best = sessions[0]
    for s in sessions:
        if s["hours"] > best["hours"]:
            best = s
    avg = average(hours_list)
    print(f"{name}: total {sum(hours_list)} hrs, average {avg:.1f}")
    print(f"Best session: day {best['day']}, {best['hours']} hrs, topic: {best['topic']}")
    top2 = sorted(sessions, key=lambda s: s["hours"], reverse=True)[0:2]
    print("Top 2 sessions:")
    for s in top2:
        print(f"  day {s['day']}: {s['topic']}, {s['hours']} hrs")
    print(feedback(avg))
