import csv
from datetime import date
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

BOOKS_FILE = Path(__file__).parent / "books.csv"


def load_books():
    with open(BOOKS_FILE, mode="r", encoding="utf-8", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


@app.get("/")
def index():
    return render_template("index.html", books=load_books())


@app.get("/book/<int:book_id>")
def book_details(book_id):
    for book in load_books():
        if int(book["id"]) == book_id:
            return render_template("book-details.html", book=book)

    return "Book not found!", 404


@app.get("/add")
def show_add_form():
    return render_template("add-book.html")


@app.post("/add")
def add_review():
    form = request.form
    required_fields = ("title", "author", "image", "genre")

    if not all(form.get(field, "").strip() for field in required_fields):
        return "Please fill in all required fields.", 400

    if form.get("stars") not in ("1", "2", "3", "4", "5"):
        return "The rating must be between 1 and 5 stars.", 400

    try:
        read_on = date.fromisoformat(form.get("read_on", ""))
    except ValueError:
        return "Please enter a valid reading date.", 400

    next_id = max((int(book["id"]) for book in load_books()), default=0) + 1

    # Without a line break at the end of the file, the new row would be
    # joined to the last one.
    needs_line_break = not BOOKS_FILE.read_bytes().endswith(b"\n")

    with open(BOOKS_FILE, mode="a", encoding="utf-8", newline="") as csv_file:
        if needs_line_break:
            csv_file.write("\n")

        csv.writer(csv_file).writerow([
            next_id,
            form["title"].strip(),
            form["author"].strip(),
            form["image"].strip(),
            form["genre"],
            read_on.isoformat(),
            form["stars"],
            form.get("review", "").strip(),
        ])

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
