import streamlit as st

class Book:
    def __init__(self, title, author, book_id, total_copies):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.total_copies = total_copies
        self.available_copies = total_copies

    def borrow_book(self):
        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False



class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

    def borrow(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)


class Library:
    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, book):
        self.books[book.book_id] = book

    def add_user(self, user):
        self.users[user.user_id] = user

    def search_by_title(self, title):
        return [book for book in self.books.values() if title.lower() in book.title.lower()]

    def search_by_author(self, author):
        return [book for book in self.books.values() if author.lower() in book.author.lower()]

    def borrow_book(self, user_id, book_id):
        if book_id in self.books and user_id in self.users:
            book = self.books[book_id]
            if book.borrow_book():
                self.users[user_id].borrow(book_id)
                return True
        return False

    def return_book(self, user_id, book_id):
        if book_id in self.books and user_id in self.users:
            book = self.books[book_id]
            book.return_book()
            self.users[user_id].return_book(book_id)
            return True
        return False


st.title("Digital Library Management System")

if "library" not in st.session_state:
    st.session_state.library = Library()
    st.session_state.library.add_user(User("U001", "Default User"))

library = st.session_state.library
user_id = "U001"

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Add New Book",
        "Search Book by Title",
        "Search Book by Author",
        "Borrow Book",
        "Return Book",
        "View All Books",
    ],
)


if menu == "Add New Book":
    st.subheader(" Add New Book")
    title = st.text_input("Title")
    author = st.text_input("Author")
    book_id = st.text_input("Book ID")
    copies = st.number_input("Total Copies", min_value=1, step=1)

    if st.button("Add Book"):
        library.add_book(Book(title, author, book_id, copies))
        st.success("Book added successfully!")


elif menu == "Search Book by Title":
    st.subheader(" Search by Title")
    title = st.text_input("Enter title")
    results = library.search_by_title(title)

    for book in results:
        st.write(f"{book.title} by {book.author} | Available: {book.available_copies}")


elif menu == "Search Book by Author":
    st.subheader(" Search by Author")
    author = st.text_input("Enter author")
    results = library.search_by_author(author)

    for book in results:
        st.write(f"{book.title} by {book.author} | Available: {book.available_copies}")


elif menu == "Borrow Book":
    st.subheader(" Borrow Book")
    book_id = st.text_input("Enter Book ID")

    if st.button("Borrow"):
        if library.borrow_book(user_id, book_id):
            st.success("Book borrowed successfully!")
        else:
            st.error("Book not available!")


elif menu == "Return Book":
    st.subheader(" Return Book")
    book_id = st.text_input("Enter Book ID")

    if st.button("Return"):
        if library.return_book(user_id, book_id):
            st.success("Book returned successfully!")
        else:
            st.error("Invalid return attempt!")


elif menu == "View All Books":
    st.subheader(" Library Inventory")
    for book in library.books.values():
        st.write(
            f"ID: {book.book_id} | {book.title} by {book.author} "
            f"| Available: {book.available_copies}/{book.total_copies}"
        )