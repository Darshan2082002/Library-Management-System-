from interfaces.repository_interface import RepositoryInterface


class BookRepository(RepositoryInterface):

    def __init__(self):
        self.books = {}

    def add(self, book):
        if book.book_id in self.books:
            raise ValueError("Book ID already exists.")
        self.books[book.book_id] = book

    def remove(self, book_id):
        if book_id in self.books:
            del self.books[book_id]
        else:
            raise ValueError("Book not found.")

    def get(self, book_id):
        return self.books.get(book_id)

    def get_all(self):
        return list(self.books.values())

    def search_by_title(self, title):
        return [
            book for book in self.books.values()
            if title.lower() in book.title.lower()
        ]

    def search_by_author(self, author):
        return [
            book for book in self.books.values()
            if author.lower() in book.author.lower()
        ]