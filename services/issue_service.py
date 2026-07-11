from models.issue_record import IssueRecord


class IssueService:

    def __init__(self):
        self.issue_records = []

    def issue_book(self, book, member):

        if not book.is_available():
            raise Exception("Book is already issued.")

        book.issue()

        record = IssueRecord(book, member)

        self.issue_records.append(record)

        return record

    def return_book(self, book):

        if book.is_available():
            raise Exception("Book is already available.")

        book.return_book()

        for record in reversed(self.issue_records):

            if record.book.book_id == book.book_id and record.return_date is None:

                record.return_book()

                break

    def get_issue_history(self):

        return self.issue_records