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