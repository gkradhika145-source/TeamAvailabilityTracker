
# Team Availability Tracker

A Flask-based web application to track team members' availability.

## Features
- Displays 6 team members.
- Green cards indicate available members.
- Grey cards indicate unavailable members.
- Toggle availability and save changes in SQLite.
- Displays the total number of available members.
- Responsive mobile-friendly layout.
- Availability remains saved after refreshing.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure
```text
TeamAvailabilityTracker/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── templates/
    └── index.html
```

## Installation and Running

1. Clone the repository:
   `git clone https://github.com/gkradhika145-source/TeamAvailabilityTracker.git`

2. Open the project folder:
   `cd TeamAvailabilityTracker`

3. Create a virtual environment:
   `python -m venv .venv`

4. Activate it on Windows:
   `.\.venv\Scripts\Activate.ps1`

5. Install dependencies:
   `pip install -r requirements.txt`

6. Run the application:
   `python app.py`

7. Open in your browser:
   `http://127.0.0.1:5000`

## Screenshots

### Desktop View
![Desktop Screenshot](screenshot-desktop.png)
![Mobile Screenshot](screenshot-mobile.png)
