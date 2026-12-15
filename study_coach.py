from tips import get_tip 
from storage import load_sessions, save_sessions 
from charts import save_hours_chart 

def average(num):
    return sum(num)/ len(num)

def feedback(avg):
    if avg >= 2:
        return "Great consistency!"
    elif avg >= 1:
        return "Decent, push a bit more."
    else:
        return "Let's build a habit."

def summarize(sessions):
    hours_list = [s["hours"] for s in sessions]
    best = max(sessions, key=lambda s: s["hours"])
    return {
        "total": sum(hours_list),
        "average": average(hours_list),
        "best": best,
    }

sessions = load_sessions()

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
    if hours < 0:
        print("Hours can't be negative.")
        continue
    if hours > 24:
        print("A day only has 24 hours.")
        continue
    topic = input("Topic: ").strip().lower()
    if not topic:
        print("Topic cannot be empty.")
        continue
    day += 1
    session = {"day" : day, "hours" : hours, "topic" : topic}
    sessions.append(session)

save_sessions(sessions)

if len(sessions) == 0:
    print("No data entered.")

else:
    stats = summarize(sessions)
    best = stats["best"]
    print(f"{name}: total {stats['total']} hrs, average {stats['average']:.1f}")
    print(f"Best session: day {best['day']}, {best['hours']} hrs, topic: {best['topic']}")
    top2 = sorted(sessions, key=lambda s: s["hours"], reverse=True)[0:2]
    print("Top 2 sessions:")
    for s in top2:
        print(f"  day {s['day']}: {s['topic']}, {s['hours']} hrs")
    print(feedback(stats["average"]))
    print(f"Tip: {get_tip(best['topic'])}")
    save_hours_chart(sessions)
    print("Chart saved to hours_by_topic.png")

