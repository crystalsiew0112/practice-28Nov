
## Simple Book Management System


books = []

while True:
    input = input("Please enter (ADD, REMOVE or SEARCH : ")


    parts = input.split(" ", 1)

    # Check if command format is correct
    if len(parts) != 2:
        print("Invalid input. Please use ADD, REMOVE or SEARCH followed by the book title and author.")
        continue

    action = parts[0].upper()
    details = parts[1]

    # ADD a book
    if action == "ADD":
        book_info = details.split(",", 1)

        if len(book_info) != 2:
            print("Invalid input. Please enter title and author.")
            continue

        title = book_info[0].strip()
        author = book_info[1].strip()

        if not title or not author:
            print("Invalid input. Please enter title and author.")
        
        elif any(book["title"].lower() == title.lower() for book in books):
            print("Book already exists.")
        
        else:
            book = {
                "title": title,
                "author": author
            }
            books.append(book)
            print("Book has been added successfully!")

    # REMOVE a book
    elif action == "REMOVE":
        title = details.strip()

        found = False

        for book in books:
            if book["title"].lower() == title.lower():
                books.remove(book)
                print("Book has been removed successfully!")
                found = True
                break

        if not found:
            print("Book not found.")

    # SEARCH for a book
    elif action == "SEARCH":
        title = details.strip()

        found = False

        for book in books:
            if book["title"].lower() == title.lower():
                print("Book found: " + book["title"] + " by " + book["author"])
                found = True
                break

        if not found:
            print("Book not found.")

    else:
        print("Invalid input. Please use ADD, REMOVE or SEARCH followed by the book title and author.")
