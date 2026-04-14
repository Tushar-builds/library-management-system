class Transaction:

    def __init__(self, member, book, action):
        self.member = member
        self.book = book
        self.action = action

    def display_transaction(self):
        return f"{self.member.name} {self.action} {self.book.title}"