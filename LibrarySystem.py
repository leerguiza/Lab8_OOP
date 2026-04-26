# ============================================================
#  Exercise 1: Library Book Management System
# ============================================================

books = []


def add_books():
    try:
        count = int(input("How many books do you want to add? "))
        if count <= 0:
            print("Please enter a positive number.")
            return
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    for i in range(count):
        print(f"\n--- Book {i + 1} ---")
        title = input("Enter book title: ").strip()
        if not title:
            print("Title cannot be empty. Skipping this book.")
            continue
        author = input("Enter author name: ").strip()
        if not author:
            print("Author cannot be empty. Skipping this book.")
            continue

        # Check for duplicate
        if any(b["title"].lower() == title.lower() for b in books):
            print(f'A book titled "{title}" already exists. Skipping.')
            continue

        books.append({"title": title, "author": author, "borrowed": False})
        print(f'"{title}" by {author} added successfully.')


def display_books():
    if not books:
        print("\nNo books in the library.")
        return
    print("\n{:<5} {:<30} {:<25} {:<10}".format("No.", "Title", "Author", "Status"))
    print("-" * 75)
    for i, b in enumerate(books, 1):
        status = "Borrowed" if b["borrowed"] else "Available"
        print("{:<5} {:<30} {:<25} {:<10}".format(i, b["title"], b["author"], status))


def borrow_book():
    title = input("Enter the title of the book to borrow: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    book = next((b for b in books if b["title"].lower() == title.lower()), None)

    if book is None:
        print(f'Error: No book titled "{title}" found in the library.')
    elif book["borrowed"]:
        print(f'Error: "{book["title"]}" is already borrowed.')
    else:
        book["borrowed"] = True
        print(f'Success: "{book["title"]}" has been borrowed.')


def return_book():
    title = input("Enter the title of the book to return: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    book = next((b for b in books if b["title"].lower() == title.lower()), None)

    if book is None:
        print(f'Error: No book titled "{title}" found in the library.')
    elif not book["borrowed"]:
        print(f'Error: "{book["title"]}" was not borrowed.')
    else:
        book["borrowed"] = False
        print(f'Success: "{book["title"]}" has been returned.')


def library_menu():
    print("\n" + "=" * 40)
    print("   LIBRARY BOOK MANAGEMENT SYSTEM")
    print("=" * 40)
    while True:
        print("\n[1] Add books")
        print("[2] Display all books")
        print("[3] Borrow a book")
        print("[4] Return a book")
        print("[5] Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_books()
        elif choice == "2":
            display_books()
        elif choice == "3":
            borrow_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    library_menu()