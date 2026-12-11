
from datetime import date, datetime
from storage import load_data, save_data


class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def display(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Available:", self.available)


class Library:

    def __init__(self):
        self.books = []
        self.records = []

        self.load_books()
        self.load_records()

    # Load books from CSV
    def load_books(self):

        data = load_data("books.csv")

        for item in data:

            book = Book(
                item["book_id"],
                item["title"],
                item["author"],
                item["available"] == "True"
            )

            self.books.append(book)

    # Load issue and return records
    def load_records(self):

        self.records = load_data("records.csv")

    # Add a new book
    def add_book(self, book):

        for b in self.books:
            if b.book_id == book.book_id:
                print("Book ID already exists!")
                return

        self.books.append(book)

        self.save_books()

        print("Book added successfully!")

    # Save book details
    def save_books(self):

        data = []

        for book in self.books:

            data.append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "available": book.available
            })

        save_data(
            "books.csv",
            ["book_id", "title", "author", "available"],
            data
        )

    # Save issue and return records
    def save_records(self):

        save_data(
            "records.csv",
            ["book_id", "student", "issue_date", "return_date", "fine"],
            self.records
        )

    # Issue a book
    def issue_book(self, book_id, student):

        for book in self.books:

            if book.book_id == book_id:

                if book.available:

                    book.available = False

                    record = {
                        "book_id": book_id,
                        "student": student,
                        "issue_date": str(date.today()),
                        "return_date": "",
                        "fine": 0
                    }

                    self.records.append(record)

                    self.save_books()
                    self.save_records()

                    print("Book issued successfully!")
                    return

                else:
                    print("Book is already issued!")
                    return

        print("Book ID not found!")

    # Return a book and calculate fine
    def return_book(self, book_id):

        for record in self.records:

            if record["book_id"] == book_id and record["return_date"] == "":

                issue = datetime.strptime(
                    record["issue_date"], "%Y-%m-%d"
                ).date()

                today = date.today()

                days = (today - issue).days

                fine = 0

                if days > 14:
                    fine = (days - 14) * 5

                record["return_date"] = str(today)
                record["fine"] = fine

                for book in self.books:

                    if book.book_id == book_id:
                        book.available = True

                self.save_books()
                self.save_records()

                print("Book returned successfully!")
                print("Total days:", days)
                print("Fine: ₹", fine)

                return

        print("No active issue record found!")

    # Display all books
    def display_books(self):

        if len(self.books) == 0:
            print("No books available!")
            return

        for book in self.books:
            book.display()

    # Display transaction records
    def display_records(self):

        if len(self.records) == 0:
            print("No records found!")
            return

        for record in self.records:

            print("\nBook ID:", record["book_id"])
            print("Student:", record["student"])
            print("Issue Date:", record["issue_date"])
            print("Return Date:", record["return_date"])
            print("Fine: ₹", record["fine"])
