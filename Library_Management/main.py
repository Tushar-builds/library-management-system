from book import Book
from member import Member
from library import Library
from transaction import Transaction


library = Library()

book1 = Book("Atomic Habits", "James Clear", "101")
book2 = Book("Deep Work", "Cal Newport", "102")
book3 = Book("Clean Code", "Robert Martin", "103")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

member1 = Member("Tushar", "M01")
member2 = Member("Rahul", "M02")

library.register_member(member1)
library.register_member(member2)

library.issue_book(book1,member1)

transaction1 = Transaction(member1,book1,'borrowed')


library.return_book(book1,member1)




