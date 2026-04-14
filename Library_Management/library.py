
from transaction import Transaction
class Library:

    def __init__(self, books=None, members=None):
        self.books = books if books else []
        self.members = members if members else []
        self.issued_books = []
        self.transactions = []

    def add_book(self, book):
        self.books.append(book)

    def register_member(self, member):
        self.members.append(member)

    def issue_book(self, book, member):

        if book.is_available:
            book.is_available = False
            self.issued_books.append(book)

            transaction = Transaction(member, book, "borrowed")
            self.transactions.append(transaction)

            print("Book issued")

        else:
            print("Book unavailable")

    def return_book(self, book, member):

        if book in self.issued_books:
            book.is_available = True
            self.issued_books.remove(book)

            transaction = Transaction(member, book, "returned")
            self.transactions.append(transaction)

            print("Book returned")

        else:
            print("This book was not issued")