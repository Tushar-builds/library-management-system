# magic methods are special methods in python that start and end with double underscores.
# They are also called dunder methods.
# They are used to define the behavior of an object when it is used in a certain way.
# For example, the __str__ method is used to define the behavior of an object when it is printed.
# we also implements operator overloading using magic methods.

class Employee:
    raise_amount = 1.04
    num_of_emps = 0

    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first+ '.' + last + '@gmail.com'
        Employee.num_of_emps += 1

    def fullname(self):
        return '{} {}'.format(self.first,self.last)
    
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

    def __repr__(self):
        return "Employee('{}', '{}', {})".format(self.first, self.last, self.pay)
    def __str__(self):
        return '{} - {}'.format(self.fullname(), self.email)
    def __add__(self, other):
        return self.pay + other.pay
    def __len__(self):
        return len(self.fullname())
    

emp_1 = Employee("John", "Doe", 50000)
emp_2 = Employee("Jane", "Smith", 60000)

print(emp_1) # when we print an object, it calls the __str__ method of the class. If the __str__ method is not defined, it calls the __repr__ method of the class.

# print(repr(emp_1))

# print(emp_1.__repr__()) # we can also call the __repr__ method directly.
# print(emp_1.__str__()) # we can also call the __str__ method directly.

# print(1+2) # when we use the + operator, it calls the __add__ method of the class.
# print(int.__add__(1,2)) # we can also call the __add__ method directly.
# print(str.__add__('Hello', 'World')) # we can also call the __add__ method of the str class directly.
# print(str.__len__('hello')) # we can also call the __len__ method of the str class directly.


print(emp_1 + emp_2) # when we use the + operator with two Employee objects, it calls the __add__ method of the Employee class.

print(len(emp_1)) # when we use the len() function with an Employee object, it calls the __len__ method of the Employee class.


