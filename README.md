
# Personal Expense Tracker

## Project Description

Personal Expense Tracker is a Python command-line application
designed to help users manage their personal income and expenses.
The application uses SQLite to store financial data.

The main objective of this project is to provide a simple and
organized way to record transactions, manage categories,
and analyze personal finances.

## Features

- Add, view, and update categories.
- Add, view, and update financial transactions.
- Record income and expenses.
- Validate user input.
- Calculate total income, total expenses, and balance.
- Display expenses by category.
- Generate monthly financial reports.
- Export transactions to a CSV file.
- Customize application settings using a JSON file.
- Automated unit tests.

## Technologies Used

- Python
- SQLite
- CSV
- JSON
- unittest
- Git and GitHub

## Requirements

- Python 3
- No external Python packages are required.

The project uses only the Python standard library.

## Installation

Clone the repository:

```bash
git clone https://github.com/JommanaLamdi/personal-expense-tracker.git
cd personal-expense-tracker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the requirements:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run the following command from the project directory:

```bash
python main.py
```

The application automatically creates the SQLite database
if it does not exist.

## Main Menu

```text
1. Add category
2. View categories
3. Update category
4. Add transaction
5. View transactions
6. Update transaction
7. Financial summary
8. Expenses by category
9. Monthly report
10. Export to CSV
0. Exit
```

## Configuration

The application provides default configuration settings.

To customize these settings, copy `settings.example.json`
to `settings.json`.

The available settings are:

- `database_path`: SQLite database file path.
- `currency`: Currency label used by the application.
- `default_export_path`: Default CSV export file path.

The local `settings.json` file is excluded from Git.

If the configuration file is missing, the application
uses the default settings.

## CSV Export

Select option 10 from the main menu to export transactions
to a CSV file.

The exported file can be opened in Microsoft Excel
or other spreadsheet applications.

## Running Tests

Run the automated tests using:

```bash
python -m unittest discover -s tests -v
```

The project includes 12 automated tests covering database
operations, input validation, financial reports, and CSV export.

## Project Structure

```text
personal-expense-tracker/
├── expense_tracker/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── database.py
│   ├── export.py
│   └── reports.py
├── tests/
│   ├── test_database.py
│   ├── test_export.py
│   └── test_reports.py
├── .gitignore
├── main.py
├── requirements.txt
├── settings.example.json
└── README.md
```



## Sample Database

The sample database (`expenses.db`) is attached separately
to the project submission on Toledo.

To use the sample data, place the database file in the
root directory of the project, next to `main.py`,
before running the application.

The application was tested with Python 3.14.7.


## Author

Jummana abuLamddi

