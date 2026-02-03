# CSV to PostgreSQL Loader

Automates loading multiple CSV files from a folder into a PostgreSQL database, with a `load_date` column added from the file name.

---

## Features
- Automatically reads all `.csv` files in a folder.
- Adds a `load_date` column from each file name.
- Combines all CSVs into a single DataFrame.
- Loads the final DataFrame into a PostgreSQL table.

---

## Screenshots

**Before Loading:**  

![Before Loading](./img/p1.png)

**After Loading:**  

![After Loading](./img/p2.png)

> Shows the database before and after running the script in DBeaver.

---

## Requirements
- Python 3.7+
- pandas
- SQLAlchemy
- psycopg2
- PostgreSQL

Install dependencies:

```bash
pip install pandas sqlalchemy psycopg2
