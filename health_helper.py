"""Console mood check-in and chart."""

import csv
from datetime import datetime
from pathlib import Path

MOODS = ("sad", "stressed", "happy")
LOG_PATH = Path("mood_log.csv")
TIPS = {
    "happy": "That's great, {name}! Keep spreading positivity 😊",
    "sad": "I'm sorry to hear that, {name}! Try writing down three things you're grateful for 💛",
    "stressed": "Take a slow, comfortable breath, {name}. 🌿",
}


def save_entries(entries, path=LOG_PATH):
    """Append entries in the existing CSV format."""
    if not entries:
        return
    path = Path(path)
    needs_header = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("time", "name", "mood"))
        if needs_header:
            writer.writeheader()
        writer.writerows(entries)


def plot_entries(entries, name):
    """Plot the recorded moods as labeled categories."""
    import matplotlib.pyplot as plt

    times = [datetime.fromisoformat(str(entry["time"])) for entry in entries]
    values = [MOODS.index(entry["mood"]) for entry in entries]
    plt.figure(figsize=(8, 4))
    plt.plot(times, values, marker="o")
    plt.yticks(range(len(MOODS)), MOODS)
    plt.title(f"{name}'s Mood Tracker")
    plt.xlabel("Date/Time")
    plt.ylabel("Mood")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def main():
    print("Welcome to the Health Helper Bot!")
    name = input("What's your name? ").strip() or "friend"
    print(f"Hi {name}! Type 'exit' to finish.")
    entries = []
    while True:
        mood = input("How are you feeling today? (happy/sad/stressed/exit): ").strip().lower()
        if mood == "exit":
            break
        if mood not in TIPS:
            print("Please choose happy, sad, stressed, or exit.")
            continue
        print(TIPS[mood].format(name=name))
        entries.append({"time": datetime.now().isoformat(), "name": name, "mood": mood})

    if not entries:
        print("No moods recorded. Goodbye!")
        return
    try:
        save_entries(entries)
    except OSError as error:
        print(f"Could not save mood data: {error}")
        return
    print(f"Mood data saved to {LOG_PATH}.")
    plot_entries(entries, name)


if __name__ == "__main__":
    main()
