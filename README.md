# CS50P

[Chinese version](README.zh-CN.md) | [English version](README.md)

Personal CS50P solutions and notes — Harvard's Introduction to Programming with Python.

Course: [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/)

## Progress

| Week | Topic | Status |
| ---- | ----- | ------ |
| 0 | Functions, Variables | ⬜ |
| 1 | Conditionals | ⬜ |
| 2 | Loops | ⬜ |
| 3 | Exceptions | ⬜ |
| 4 | Libraries | ⬜ |
| 5 | Unit Tests | ⬜ |
| 6 | File I/O | ⬜ |
| 7 | Regular Expressions | ⬜ |
| 8 | Object-Oriented Programming | ⬜ |
| 9 | Et Cetera | ⬜ |
| — | Final Project | ⬜ |

## Structure

- `00-functions/` – `09-et-cetera/`: problem set solutions for each week
- `final-project/`: final project
- Each week folder has a `notes.md` with takeaways.

## Setup and checking

First-time setup (check50 lives in a repo-local virtual environment):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Before working on a problem set, activate the environment and check from the problem folder:

```sh
source .venv/bin/activate
cd 00-functions
check50 cs50/problems/2022/python/indoor
```

Each problem's check50 command is on its problem page (the last part is the problem name); run it from the folder containing your code, one problem at a time.
