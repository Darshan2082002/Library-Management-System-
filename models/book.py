from models.book_status import BookStatus


class Book:
    def __init__(self, book_id, title, author, isbn):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = BookStatus.AVAILABLE

    def issue(self):
        self.status = BookStatus.ISSUED

    def return_book(self):
        self.status = BookStatus.AVAILABLE

    def is_available(self):
        return self.status == BookStatus.AVAILABLE

    def __str__(self):
        return (
            f"Book ID : {self.book_id}\n"
            f"Title   : {self.title}\n"
            f"Author  : {self.author}\n"
            f"ISBN    : {self.isbn}\n"
            f"Status  : {self.status.value}"
        )