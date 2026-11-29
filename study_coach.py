def average(study_hrs):
    return sum(study_hrs)/ len(study_hrs)

def feedback(avg):
    if avg >= 2:
        return "Great consistency!"
    elif avg >= 1:
        return "Decent, push a bit more."
    else:
        return "Let's build a habit."

name = input("Name: ")

study_hrs = []
while True:
        hrs = input("Hours of study or 'q' to quit: ")
        if hrs == "q":
            break
        study_hrs.append(float(hrs))
if len(study_hrs) == 0:
    print("No data entered.")
else:
    avg = average(study_hrs)
    print(f"{name}: total {sum(study_hrs)} hrs, average {avg:.1f}")
    print(f"Best day: {max(study_hrs)}")
    print(f"Top 2 days: {sorted(study_hrs, reverse=True)[0:2]}")
    print(feedback(avg))
