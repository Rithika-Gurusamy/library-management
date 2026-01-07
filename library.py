class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False  

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.book_id} - {self.title} by {self.author} [{status}]"

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed {book.title}")
        else:
            print(f"Sorry, {book.title} is already borrowed.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            print(f"{self.name} returned {book.title}")
        else:
            print(f"{self.name} doesn’t have {book.title}.")

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("Book ID already exists!")
            return
        self.books[book_id] = Book(book_id, title, author)
        print(f"Book '{title}' added to library.")

    def add_member(self, member_id, name):
        if member_id in self.members:
            print("Member ID already exists!")
            return
        self.members[member_id] = Member(member_id, name)
        print(f"Member '{name}' registered.")

    def borrow_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if member and book:
            member.borrow_book(book)
        else:
            print("Invalid member ID or book ID.")

    def return_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if member and book:
            member.return_book(book)
        else:
            print("Invalid member ID or book ID.")

    def display_books(self):
        print("\n--- Library Books ---")
        for book in self.books.values():
            print(book)

def main():
    library = Library()
    while True:
        print("\n==== Library Management System ====")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Display Books")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter book ID: ")
            title = input("Enter book title: ")
            author = input("Enter author: ")
            library.add_book(book_id, title, author)

        elif choice == "2":
            member_id = input("Enter member ID: ")
            name = input("Enter member name: ")
            library.add_member(member_id, name)

        elif choice == "3":
            member_id = input("Enter member ID: ")
            book_id = input("Enter book ID: ")
            library.borrow_book(member_id, book_id)

        elif choice == "4":
            member_id = input("Enter member ID: ")
            book_id = input("Enter book ID: ")
            library.return_book(member_id, book_id)

        elif choice == "5":
            library.display_books()

        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
