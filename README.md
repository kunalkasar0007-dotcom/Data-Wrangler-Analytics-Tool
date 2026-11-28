# Data Wrangler Analytics Tool

A beginner-friendly **Python Data Structures Mini-Project** that cleans messy user records, removes duplicate entries, analyzes email domains using set operations, and generates a formatted analytics report using core built-in Python data structures (with zero external dependencies).

---

## Project Overview

Real-world datasets often contain inconsistent casing, extra whitespace, duplicate records, and invalid or disposable email domains. **Data Wrangler Analytics Tool** simulates a clean ETL-style (Extract, Transform, Load) pipeline using only Python's standard built-in features:

- **Strings**: Normalizing raw text with `strip()`, `split()`, `lower()`, and `title()`.
- **Lists & List Comprehensions**: Filtering active users, extracting fields, and transforming data with `append()`, `sort()`, and `remove()`.
- **Tuples**: Storing immutable cleaned user records, performing tuple unpacking, and analyzing frequencies/positions with `count()` and `index()`.
- **Sets**: Deduplicating user emails, collecting unique email domains, identifying banned domains, and running set operations (`&` intersection, `-` difference, `|` union, `^` symmetric difference).
- **Dictionaries & Dictionary Comprehensions**: Building structured user directories and summary counts, then printing a formatted report with `.items()`.

---

## Project Structure

```text
.
├── data_wrangler.py   # Main Python script implementing the data wrangling pipeline
└── README.md          # Project documentation and usage instructions
```

---

## Requirements

- **Python 3.7+** (uses only built-in Python types and methods; no external libraries required)

---

## How to Run

1. Open a terminal or command prompt and navigate to the project folder:
   ```bash
   cd "c:\Users\kunal\OneDrive\Documents\New folder"
   ```
2. Run the script:
   ```bash
   python data_wrangler.py
   ```
   *(On some systems, you may need to use `python3 data_wrangler.py`.)*

---

## Output Sections

When executed, `data_wrangler.py` prints six clearly labeled sections:

1. **Raw Input Data** — Displays the initial messy user records.
2. **Cleaned & Deduplicated Users** — Shows normalized user tuples after duplicate removal.
3. **List Operations & List Comprehensions** — Demonstrates sorted names, active user filtering, and list methods.
4. **Tuples, Unpacking, `count()` & `index()`** — Unpacks immutable records and queries department counts/positions.
5. **Sets & Email Domain Analysis** — Compares unique domains against banned and trusted domain sets.
6. **Formatted Analytics Report (Using `.items()`)** — Prints department counts, account status summaries, and the final valid user directory.
