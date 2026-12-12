# Library Management System

A menu-driven library management demo written in Python. It uses object-oriented programming and stores book records in a tab-delimited text file named `books.csv`.

## Features

- Add, view, search, update, and delete books
- Mark books as issued and returned
- Save changes to the local data file

## Requirements

- Python 3
- No third-party packages; the program uses Python's standard-library `csv` module

## Data file

Run the program from the repository directory. It expects `books.csv` in the current working directory. Despite the `.csv` extension, the program reads and writes this file using tabs between fields. Its header must be:

```text
book_id\ttitle\tauthor\tprice\tissue
```

The repository does not currently include this data file. Create it with the header above before starting the program. Use `not issued` as the issue status for new books.

## Run

```bash
python library_management.py
```

Use the numbered menu to manage records; choose option 8 to exit.

## Project structure

- `library_management.py` — menu, book operations, and tab-delimited persistence
- `books.csv` — local book data file (created separately; not tracked here)

This is a learning project and is not designed as a production library system.