import unittest

from models.book import Book
from models.member import Member

from repository.book_repository import BookRepository
from repository.member_repository import MemberRepository

from services.catalog_service import CatalogService
from services.member_service import MemberService
from services.issue_service import IssueService

from exceptions.book_unavailable import BookUnavailableException


class TestLibraryManagementSystem(unittest.TestCase):

    def setUp(self):

        self.book_repo = BookRepository()
        self.member_repo = MemberRepository()

        self.catalog = CatalogService(self.book_repo)
        self.member_service = MemberService(self.member_repo)
        self.issue_service = IssueService()

        self.book = Book(
            "B101",
            "Python Programming",
            "Guido",
            "123456789"
        )

        self.member = Member(
            "M101",
            "Darshan",
            "darshan@gmail.com",
            "9876543210"
        )

    def test_add_book(self):

        self.catalog.add_book(self.book)

        self.assertEqual(
            self.catalog.get_book("B101"),
            self.book
        )

    def test_register_member(self):

        self.member_service.register_member(self.member)

        self.assertEqual(
            self.member_service.get_member("M101"),
            self.member
        )

    def test_issue_book(self):

        self.catalog.add_book(self.book)
        self.member_service.register_member(self.member)

        self.issue_service.issue_book(
            self.book,
            self.member
        )

        self.assertFalse(
            self.book.is_available()
        )

    def test_return_book(self):

        self.catalog.add_book(self.book)
        self.member_service.register_member(self.member)

        self.issue_service.issue_book(
            self.book,
            self.member
        )

        self.issue_service.return_book(
            self.book
        )

        self.assertTrue(
            self.book.is_available()
        )

    def test_double_issue(self):

        self.catalog.add_book(self.book)
        self.member_service.register_member(self.member)

        self.issue_service.issue_book(
            self.book,
            self.member
        )

        with self.assertRaises(BookUnavailableException):

            self.issue_service.issue_book(
                self.book,
                self.member
            )


if __name__ == "__main__":
    unittest.main()