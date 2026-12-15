import pandas as pd
import matplotlib.pyplot as plt


def save_hours_chart(sessions, filename="hours_by_topic.png"):
    df = pd.DataFrame(sessions)
    df["topic"] = df["topic"].str.strip().str.lower()
    totals = df.groupby("topic")["hours"].sum().sort_values(ascending=False)

    totals.plot(kind="bar")
    plt.title("Study hours by topic")
    plt.ylabel("Hours")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()