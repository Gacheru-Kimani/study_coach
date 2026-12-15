import pandas as pd
import matplotlib.pyplot as plt


def save_hours_chart(sessions, filename="hours_by_topic.png"):
    df = pd.DataFrame(sessions)
    df["topic"] = df["topic"].str.strip().str.lower()
    totals = df.groupby("topic")["hours"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots()
    totals.plot(kind="bar", ax=ax)
    ax.set_title("Study hours by topic")
    ax.set_ylabel("Hours")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)


def save_daily_chart(sessions, filename="hours_by_day.png"):
    df = pd.DataFrame(sessions)

    fig, ax = plt.subplots()
    df.plot(x="day", y="hours", ax=ax, marker="o")
    ax.set_title("Study hours per session")
    ax.set_ylabel("Hours")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)
    