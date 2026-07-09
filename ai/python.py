# Library Management System

library = []

# Add Book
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
    print("Book added successfully!\n")


# View Books
def view_books():
    if not library:
        print("Library is empty.\n")
        return

    print("\n------ Book List ------")
    for book in library:
        status = "Issued" if book["issued"] else "Available"
        print(f"ID: {book['id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Status: {status}")
        print("------------------------")


# Search Book
def search_book():
    search = input("Enter Book ID or Title: ").lower()

    found = False
    for book in library:
        if book["id"].lower() == search or book["title"].lower() == search:
            status = "Issued" if book["issued"] else "Available"
            print("\nBook Found")
            print("ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Status:", status)
            found = True

    if not found:
        print("Book not found.\n")


# Issue Book
def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    for book in library:
        if book["id"] == book_id:
            if book["issued"]:
                print("Book is already issued.\n")
            else:
                book["issued"] = True
                print("Book issued successfully!\n")
            return

    print("Book not found.\n")


# Return Book
def return_book():
    book_id = input("Enter Book ID to Return: ")

    for book in library:
        if book["id"] == book_id:
            if not book["issued"]:
                print("Book is already available.\n")
            else:
                book["issued"] = False
                print("Book returned successfully!\n")
            return

    print("Book not found.\n")


# Delete Book
def delete_book():
    book_id = input("Enter Book ID to Delete: ")

    for book in library:
        if book["id"] == book_id:
            library.remove(book)
            print("Book deleted successfully!\n")
            return

    print("Book not found.\n")


# Main Menu
while True:
    print("\n====== Library Management System ======")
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
        print("Thank you for using Library Management System!")
        break
    else:
        print("Invalid choice! Please try again.")