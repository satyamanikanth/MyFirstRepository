from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "4-Week Python Practice Plan for Data Engineers", ln=True, align="C")
        self.ln(5)

    def chapter_title(self, week, title):
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, f"{week}: {title}", ln=True, align="L")
        self.ln(2)

    def chapter_body(self, body):
        self.set_font("Arial", "", 11)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF()
pdf.add_page()

weeks = [
    {
        "week": "Week 1",
        "title": "Python Core Refresher & Data Structures",
        "body": """
Topics:
- Lists, Tuples, Sets, Dictionaries
- Loops, conditionals, comprehensions
- Functions, lambda, map/filter/reduce
- Error handling

Tasks:
- Count unique values in a list
- Flatten a nested list/dictionary
- Merge multiple dictionaries into one
- Build a CLI tool: check if a word is a palindrome

Resources:
- HackerRank Python Basics
- Exercism Python Track
"""
    },
    {
        "week": "Week 2",
        "title": "File Handling, JSON, and CSV Automation",
        "body": """
Topics:
- Reading/writing: .txt, .csv, .json
- Working with os, pathlib, glob
- File I/O best practices

Tasks:
- Read & merge multiple CSVs
- Extract key-values from nested JSON
- Log success/failure of file processing

Resources:
- Real Python - File Handling
- Kaggle Datasets
"""
    },
    {
        "week": "Week 3",
        "title": "APIs, Scheduling & Utility Scripts",
        "body": """
Topics:
- API calls with requests
- Parsing JSON
- schedule, time, datetime usage

Tasks:
- Pull from public API and store in CSV
- Schedule a script to run periodically
- Flatten JSON to dictionary

Resources:
- Requests Docs
- OpenWeatherMap API
- Schedule library
"""
    },
    {
        "week": "Week 4",
        "title": "pandas, ETL Simulation & Python Coding Challenges",
        "body": """
Topics:
- pandas for transformation
- Python classes for reusability
- Efficient looping, logging, try/except

Tasks:
- Clean a messy CSV
- Simulate ETL: ingest → transform → load to SQLite
- Build DataValidator class

Resources:
- pandas Cheat Sheet
- LeetCode Python Practice
"""
    }
]

for week in weeks:
    pdf.chapter_title(week["week"], week["title"])
    pdf.chapter_body(week["body"])

pdf.output("Python_Practice_Plan_Data_Engineering.pdf")
