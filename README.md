# SmartCalc - Python Calculator

SmartCalc is a command-line calculator built using Python. It performs basic and advanced mathematical operations and keeps a record of previous calculations.

![SmartCalc handling an impossible calculation and showing its history](docs/screenshot.png)

## Features

- Addition, subtraction, multiplication and division
- Power and square root calculations
- Percentage calculations
- Saves and displays calculation history
- Allows users to clear their history
- Handles invalid inputs and common errors
- Keeps a backup copy if the history file is ever damaged

## Technologies Used

- Python 3
- JSON for storing calculation history
- unittest for automated tests
- Git and GitHub for version control

## Getting Started

Clone the repository:

```bash
git clone https://github.com/clairenakae/smartcalc-python.git
```

Open the project folder:

```bash
cd smartcalc-python
```

Run the application:

```bash
python main.py
```

## Running the Tests

The tests use Python's built-in `unittest` module, so there is nothing to install:

```bash
python -m unittest
```

They run in a temporary folder and never touch your saved history.

## Project Structure

```text
smartcalc-python/
├── docs/
│   └── screenshot.png
├── main.py
├── test_main.py
├── README.md
└── .gitignore
```

The `history.json` file is generated automatically when calculations are saved.

## What I Learned

Working on this project helped me practise Python functions, loops, error handling, file management, and using Git for version control.

## Developer

Claire Nakae Runke

GitHub: https://github.com/clairenakae
