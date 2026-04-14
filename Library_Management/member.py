class Member:
    def __init__(self,name,member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_boooks = []
    
    def borrow_book(self,book):
        self.borrowed_boooks.append(book)

    def return_book(self,book):
        self.borrowed_boooks.remove(book)