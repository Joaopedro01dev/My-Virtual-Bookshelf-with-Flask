# My Virtual Bookshelf with Flask

A personal book review library called **Letrus**, built with Python and Flask. Reviews are stored in a CSV file, so no database is needed.

This is the dynamic version of [My Virtual Bookshelf](https://github.com/Joaopedro01dev/My-Virtual-Bookshelf), which was built with HTML and CSS only. The interface is in English, while the book titles, genres and reviews are in Portuguese.

## Features

- Browse all books in a responsive grid with covers and star ratings
- Open a book to see its author, genre, reading date, rating and review
- Add new reviews through a form that saves them to `books.csv`

## Tech stack

- Python and Flask
- Jinja2 templates
- HTML and CSS
- CSV for storage

## Getting started

You need [Python 3.9+](https://www.python.org/downloads/) installed.

```bash
git clone https://github.com/Joaopedro01dev/My-Virtual-Bookshelf-with-Flask.git
cd My-Virtual-Bookshelf-with-Flask
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

The app runs in Flask's debug mode, which is meant for local use only.

## Routes

| Method | Route | Description |
|---|---|---|
| GET | `/` | Lists all books |
| GET | `/book/<id>` | Shows the details of a book |
| GET | `/add` | Shows the new review form |
| POST | `/add` | Saves a new review |

## Project structure

```text
My-Virtual-Bookshelf-with-Flask/
├── static/
│   ├── assets/images/
│   └── css/style.css
├── templates/
│   ├── add-book.html
│   ├── book-details.html
│   ├── index.html
│   └── layout.html
├── app.py
├── books.csv
├── requirements.txt
├── LICENSE
└── README.md
```

## License

The code is released under the MIT License. See [LICENSE](LICENSE) for details. Book covers belong to their respective owners and are not covered by this license.
