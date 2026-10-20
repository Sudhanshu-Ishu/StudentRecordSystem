# Student Record Management System

A Python-based application developed as part of the CodeNova Python Programming Internship.

## Features

- Add new student records
- View all student records
- Search students by ID or name
- Update existing student details
- Delete student records with confirmation
- Validate student ID, age, email, and GPA
- Prevent duplicate student IDs
- Store records persistently using JSON
- Handle missing or unreadable data files

## Technologies Used

- Python 3
- JSON
- Python standard libraries: `json` and `os`

## Requirements

- Python 3 installed on your computer

No external packages are required.

## How to Run

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Run the application:

   ```bash
   python main.py
   ```

4. Follow the menu displayed in the terminal.

## Student Information

Each record contains:

- Student ID
- Name
- Age
- Email
- GPA

GPA must be between 0 and 4.

## Data Storage

Student records are stored locally in `students.json`. The application creates or updates this file when records are added, modified, or deleted.

Keep a backup of important records before making changes to the data file.

## Project Purpose

This project demonstrates Python programming fundamentals, CRUD operations, input validation, exception handling, and persistent local data storage.

## Internship

**Organization:** CodeNova  
**Track:** Python Programming  
**Project:** Student Record Management System