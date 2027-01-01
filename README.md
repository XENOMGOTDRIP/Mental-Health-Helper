# Mental Health Helper – Mental Wellness Bot

By Arinjay Manga, Rotary Hackathon 2025 participant.

A simple Python console chatbot for reflecting on your mood. It offers short responses, records entries in a CSV file, and plots the current session. This is a reflection tool and does not provide medical advice.

## Run locally

Install Python 3 and matplotlib:

```sh
python3 -m pip install matplotlib
python3 health_helper.py
```

Enter your name, then choose happy, sad, or stressed. Type exit to save the session to mood_log.csv and display the chart. Each session appends to the existing log. The chart categories are illustrative and do not represent a clinical scale.

## Tests

```sh
python3 -m unittest -v
```

The log contains names and moods in plain CSV format. Choose an appropriate location and handle the file with care.

## Purpose

Built for Rotary Hackathon 2025 under the theme “Service Above Self: Tech to Serve.”
