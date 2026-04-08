# library_management.py

library = []


def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "issued": False
    }

    library.append(book)
    print("Book added successfully.\n")


def view_books():
    if not library:
        print("No books in library.\n")
        return

    print("\nLibrary Books:")
    for book in library:
        status = "Issued" if book["issued"] else "Available"
        print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Status: {status}")
    print()


def search_book():
    keyword = input("Enter book title to search: ").lower()
    found = False

    for book in library:
        if keyword in book["title"].lower():
            status = "Issued" if book["issued"] else "Available"
            print(f"ID: {book['id']} | Title: {book['title']} | Author: {book['author']} | Status: {status}")
            found = True

    if not found:
        print("Book not found.")
    print()


def issue_book():
    book_id = input("Enter Book ID to issue: ")

    for book in library:
        if book["id"] == book_id:
            if book["issued"]:
                print("Book is already issued.\n")
            else:
                book["issued"] = True
                print("Book issued successfully.\n")
            return

    print("Book ID not found.\n")


def return_book():
    book_id = input("Enter Book ID to return: ")

    for book in library:
        if book["id"] == book_id:
            if not book["issued"]:
                print("Book was not issued.\n")
            else:
                book["issued"] = False
                print("Book returned successfully.\n")
            return

    print("Book ID not found.\n")


def delete_book():
    book_id = input("Enter Book ID to delete: ")

    for book in library:
        if book["id"] == book_id:
            library.remove(book)
            print("Book deleted successfully.\n")
            return

    print("Book ID not found.\n")


def menu():
    while True:
        print("===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            delete_book()
        elif choice == "7":
            print("Thank you for using Library Management System.")
            break
        else:
            print("Invalid choice. Please try again.\n")


menu()