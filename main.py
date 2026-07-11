from models.book import Book
from models.member import Member

from services.library_service import LibraryService

from exceptions.book_not_found import BookNotFoundException
from exceptions.member_not_found import MemberNotFoundException
from exceptions.book_unavailable import BookUnavailableException
from exceptions.invalid_return import InvalidReturnException
from exceptions.duplicate_book import DuplicateBookException
from exceptions.duplicate_member import DuplicateMemberException


library = LibraryService()


def menu():

    print("\n" + "=" * 45)
    print("      LIBRARY MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Book")
    print("2. Register Member")
    print("3. View Books")
    print("4. View Members")
    print("5. Search Book")
    print("6. Issue Book")
    print("7. Return Book")
    print("8. View Issue History")
    print("9. Exit")


while True:

    menu()

    choice = input("\nEnter Choice : ")

    try:

        if choice == "1":

            book = Book(

                input("Book ID : "),
                input("Title : "),
                input("Author : "),
                input("ISBN : ")

            )

            library.catalog.add_book(book)

            print("\nBook Added Successfully.")

        elif choice == "2":

            member = Member(

                input("Member ID : "),
                input("Name : "),
                input("Email : "),
                input("Phone : ")

            )

            library.members.register_member(member)

            print("\nMember Registered Successfully.")

        elif choice == "3":

            books = library.catalog.get_all_books()

            if not books:

                print("\nNo Books Found.")

            else:

                for book in books:

                    print()

                    print(book)

                    print("-" * 40)

        elif choice == "4":

            members = library.members.get_all_members()

            if not members:

                print("\nNo Members Found.")

            else:

                for member in members:

                    print()

                    print(member)

                    print("-" * 40)

        elif choice == "5":

            title = input("Enter Title : ")

            books = library.catalog.search_title(title)

            if not books:

                print("No Books Found")

            else:

                for book in books:

                    print(book)

        elif choice == "6":

            book_id = input("Book ID : ")

            member_id = input("Member ID : ")

            book = library.catalog.get_book(book_id)

            member = library.members.get_member(member_id)

            if book is None:

                raise BookNotFoundException(book_id)

            if member is None:

                raise MemberNotFoundException(member_id)

            library.issue_service.issue_book(book, member)

            print("Book Issued Successfully.")

        elif choice == "7":

            book_id = input("Book ID : ")

            book = library.catalog.get_book(book_id)

            if book is None:

                raise BookNotFoundException(book_id)

            library.issue_service.return_book(book)

            print("Book Returned Successfully.")

        elif choice == "8":

            records = library.issue_service.get_issue_history()

            if not records:

                print("No Records Found")

            else:

                for record in records:

                    print()

                    print(record)

                    print("-" * 40)

        elif choice == "9":

            print("\nThank You.")

            break

        else:

            print("\nInvalid Choice.")

    except (
        DuplicateBookException,
        DuplicateMemberException,
        BookUnavailableException,
        InvalidReturnException,
        BookNotFoundException,
        MemberNotFoundException,
    ) as e:

        print("\nError :", e)