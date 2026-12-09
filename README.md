# Python Practice

The code I wrote while learning Python, one folder per day.

## Credits

I learned these projects from Dr. Angela Yu's course **100 Days of Code: The Complete Python Pro Bootcamp** on Udemy. The project ideas, starter code and sample data (such as the quiz questions, French word list and letter templates) come from the course. The code in each folder is my own work while following along.

## Folder structure

```
.
├── python-practice/
│   ├── day-01/ … day-37/
├── .env.example        # Template for the API keys some days need
├── requirements.txt
└── README.md
```

## Highlights

| Day | Project |
|-----|---------|
| 14 | Higher / Lower game |
| 16 | Coffee machine (OOP) |
| 17 / 34 | Quiz app (console, then Tkinter GUI) |
| 18 | Hirst-style dot painting (turtle) |
| 20-21 | Snake game |
| 22 | Pong |
| 23 | Turtle crossing game |
| 26 | NATO phonetic alphabet |
| 28 | Pomodoro timer |
| 29 | Password manager (Tkinter + JSON) |
| 31 | Flash-card app |
| 32 | Automatic birthday wisher (smtplib) |
| 33 | ISS overhead notifier |
| 35 | Rain alert (OpenWeatherMap) |
| 36 | Stock news alert (Alpha Vantage, NewsAPI, Twilio) |
| 37 | Habit tracker (Pixela API) |

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Days 32, 33, 35, 36 and 37 need API keys. Copy the template and fill in your own keys:

```bash
copy .env.example .env          # macOS/Linux: cp .env.example .env
```

Run each script from inside its own folder, because the scripts use relative file paths:

```bash
cd python-practice/day-26
python main.py
```

Images are not included in this repo, so the Tkinter apps for days 28, 29, 31 and 34 need their image files added back before they run.
