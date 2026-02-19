books = []

def add_book():
    book_id = input("Enter Book ID:")
    title = input("Enter Book Title:")
    author = input("Enter Book Author:")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True
    }

    books.append(book)
    print("Book added Successfully")

def view_books():
    if not books:
        print("No Books Available")
        return
    
    for book in books:
        print("-" * 30)
        print("ID", book["id"])
        print("Title", book["title"])
        print("Author", book["author"])
        print("Availibility", "Yes" if book["available"] else "No")

def search_book():
    search_id = input("Enter Book ID:")

    for book in books:
        if book["id"] == search_id:
            print("Book Found")
            print(book)
            return
        
    print("Book not Found")

def issue_book():
    search_id = input("Enter Book ID to Issue:")

    for book in books:
        if book["id"] == search_id:
            if book["available"]:
                book["available"] = False
                print("Books Successfully Issued")
            else:
                print("Book already Issued")
            return
            
    print("Book not Found")

def return_book():
    search_id = input("Enter Book ID to Return:")

    for book in books:
        if book["id"] == search_id:
            if book["availabe"]:
                book["available"] = True
                print("Book Successfully Returned")
            else:
                print("Book was not issued")
            return
    
    print("Book not found")

def delete_book():
    search_id = input("Enter Book ID to Delete:")

    for book in books:
        if book["id"] == search_id:
            books.remove(book)
            print("Book Deleted")
            return
        
    print("Book not Found")

def menu():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Books")
        print("4. Issue Books")
        print("5. Return Books")
        print("6. Delete Books ")
        print("7. Exit")

        choice = input("Choose an option:")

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
            print("Exiting Program")
            break
        else:
            print("Invalid Option")

menu()






