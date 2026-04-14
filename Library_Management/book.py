class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    def display_info(self):
        return "title:- {}, author:- {}".format(self.title, self.author)


obj_1 = Book("Atomic Habits", "James Clear", "12345")

print(obj_1.display_info())