from datetime import datetime


class IssueRecord:

    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.issue_date = datetime.now()
        self.return_date = None

    def return_book(self):
        self.return_date = datetime.now()

    def __str__(self):
        return (
            f"{self.book.title} -> {self.member.name}\n"
            f"Issued : {self.issue_date}\n"
            f"Returned : {self.return_date}"
        )