# CS50P

[Chinese version](README.zh-CN.md) | [English version](README.md)

Personal CS50P solutions and notes — Harvard's Introduction to Programming with Python.

Course: [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/)

## Progress

| Week | Topic | Status |
| ---- | ----- | ------ |
| 0 | Functions, Variables | ✅ |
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
- `learning-by-official-tutorial/`: notes from the official Python tutorial, with a learning roadmap
- Each week folder has a `notes.md` with takeaways.

## Setup and checking

First-time setup (check50 lives in a repo-local virtual environment):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Before checking for the first time, log into <https://submit.cs50.io> with your GitHub account and authorize it to activate check50. This is a one-time step. Locally, check50 authenticates with your existing GitHub SSH key, or a personal access token with the `repo` scope if you do not use SSH.

Before working on a problem set, activate the environment and check from the problem folder:

```sh
source .venv/bin/activate
cd 00-functions
check50 cs50/problems/2022/python/indoor
submit50 cs50/problems/2022/python/indoor
```

Each problem's check50 and submit50 commands are on its problem page (the last part is the problem name); run them from the folder containing your code, one problem at a time. check50 only checks; submit50 submits for grading.
