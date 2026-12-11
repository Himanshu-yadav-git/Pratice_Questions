
from models import Book, Library


library = Library()


while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")

    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Records")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)

        library.add_book(book)

    elif choice == "2":

        library.display_books()

    elif choice == "3":

        book_id = input("Enter Book ID: ")
        student = input("Enter Student Name: ")

        library.issue_book(book_id, student)

    elif choice == "4":

        book_id = input("Enter Book ID: ")

        library.return_book(book_id)

    elif choice == "5":

        library.display_records()

    elif choice == "6":

        print("Thank you for using Library Management System!")
        break

    else:

        print("Invalid choice! Please try again.")
