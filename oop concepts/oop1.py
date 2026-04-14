# Method: A method is a funtion that is associated with a class.


# A class is an instance for creating objects. It is a blueprint for creating objects. It defines the properties and behaviors of the objects.

class Employee:
    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first+ '.' + last + '@gmail.com'

    def fullname(self):
        return '{} {}'.format(self.first,self.last)

emp_1 = Employee("John", "Doe", 50000)
emp_2 = Employee("Jane", "Smith", 60000)
# These are two unique instances of the Employee class.
# instance variable is the data for a particular instance of a class. It is defined inside the __init__ method of the class and is accessed using the self keyword.

print(emp_1)
print(emp_2)
print(emp_1.fullname())
print(emp_2.fullname())

# class variables are the variables that are shared among all instances of a class. They are defined outside the __init__ method and are accessed using the class name.