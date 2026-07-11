```mermaid
classDiagram

class Book{
    +String bookId
    +String title
    +String author
    +String isbn
    +BookStatus status
    +issue()
    +returnBook()
    +isAvailable()
}

class Member{
    +String memberId
    +String name
    +String email
    +String phone
}

class IssueRecord{
    +Date issueDate
    +Date returnDate
    +returnBook()
}

class BookRepository{
    +add(Book)
    +remove(bookId)
    +get(bookId)
    +getAll()
    +searchByTitle()
    +searchByAuthor()
}

class MemberRepository{
    +add(Member)
    +remove(memberId)
    +get(memberId)
    +getAll()
}

class CatalogService{
    +addBook()
    +removeBook()
    +searchBook()
    +getBook()
}

class MemberService{
    +registerMember()
    +removeMember()
    +getMember()
}

class IssueService{
    +issueBook()
    +returnBook()
    +getIssueHistory()
}

class LibraryService

BookRepository --> Book
MemberRepository --> Member
CatalogService --> BookRepository
MemberService --> MemberRepository
IssueService --> Book
IssueService --> Member
IssueService --> IssueRecord
LibraryService --> CatalogService
LibraryService --> MemberService
LibraryService --> IssueService
```
```mermaid
sequenceDiagram

actor Librarian

participant Main
participant LibraryService
participant CatalogService
participant MemberService
participant IssueService
participant BookRepository
participant MemberRepository

Librarian->>Main: Issue Book

Main->>LibraryService: issueBook()

LibraryService->>CatalogService: getBook(bookId)

CatalogService->>BookRepository: get(bookId)

BookRepository-->>CatalogService: Book

CatalogService-->>LibraryService: Book

LibraryService->>MemberService: getMember(memberId)

MemberService->>MemberRepository: get(memberId)

MemberRepository-->>MemberService: Member

MemberService-->>LibraryService: Member

LibraryService->>IssueService: issueBook(Book, Member)

IssueService-->>LibraryService: Success

LibraryService-->>Main: Book Issued

Main-->>Librarian: Display Success
```
```mermaid
flowchart LR

L[Librarian]

A(Add Book)
B(Register Member)
C(Search Book)
D(Issue Book)
E(Return Book)
F(View Books)
G(View Members)

L --> A
L --> B
L --> C
L --> D
L --> E
L --> F
L --> G
```
```mermaid
stateDiagram-v2

[*] --> Available

Available --> Issued : Issue Book

Issued --> Available : Return Book
```
```mermaid
flowchart TB

LibraryManagementSystem

LibraryManagementSystem --> Models
LibraryManagementSystem --> Repository
LibraryManagementSystem --> Services
LibraryManagementSystem --> Interfaces
LibraryManagementSystem --> Exceptions
LibraryManagementSystem --> Tests
LibraryManagementSystem --> UML
```
```mermaid
flowchart LR

Main --> LibraryService

LibraryService --> CatalogService
LibraryService --> MemberService
LibraryService --> IssueService

CatalogService --> BookRepository
MemberService --> MemberRepository

IssueService --> BookRepository
IssueService --> MemberRepository
```