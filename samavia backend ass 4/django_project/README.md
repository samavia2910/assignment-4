# Assignment 04 - Django project

Advanced Back-End Development (CS02338|11), The University of Lahore.
Student: Nafeesa Naveed, SAP ID 70154461. Instructor: Tahir Ilyas.

The assignment has two model designs, so there are two self-contained projects:

| Folder       | Model design                                  |
|--------------|-----------------------------------------------|
| `question1/` | `Book` with `author` as a `CharField`         |
| `question2/` | `Author` model, `Book.author` is a ForeignKey |

Each has its own SQLite database, so they do not affect each other.

## Setup (Python 3.10 or newer)

Run from this folder:

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

On some systems the command is `python3` instead of `python`.

## Question 1

```bash
cd question1
python manage.py migrate
python populate_data.py
python query_all_books.py
python query_book_by_id.py 3
python manage.py test
cd ..
```

## Question 2

```bash
cd question2
python manage.py migrate
python populate_data.py
python query_author_books.py 1
python query_author_book_counts.py
python manage.py test
cd ..
```

Running a query script for one record without an ID makes it ask for one.
IDs 1, 2, 3... assume a freshly migrated database.

## Optional: browser and admin

Inside either folder:

```bash
python manage.py createsuperuser
python manage.py runserver
```

* Admin: http://127.0.0.1:8000/admin/
* Question 1 JSON: `/books/` and `/books/1/`
* Question 2 JSON: `/authors/` and `/authors/1/`
