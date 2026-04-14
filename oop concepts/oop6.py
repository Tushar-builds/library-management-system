class Employee:
    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
        # self.email = first+ '.' + last + '@gmail.com'

    @property # this will allow us to access the email method as an attribute instead of a method.
    def email(self):
        return self.first + '.' + self.last + '@gmail.com'
    @property
    def fullname(self):
        return '{} {}'.format(self.first,self.last)
    
    @fullname.setter # this will allow us to set the value of the fullname property.
    def fullname(self, name):
        first, last = name.split(' ')
        self.first = first
        self.last = last

    @fullname.deleter # this will allow us to delete the fullname property.
    def fullname(self):
        print('Delete Name!')
        self.first = None
        self.last = None



emp_1 = Employee("John", "Doe", 50000)

# emp_1.first = 'Sujal' # we can change the value of the instance variable first for the emp_1 instance.
emp_1.fullname = 'Sujal Kumar' # we can also change the value of the fullname property for the emp_1 instance.

print(emp_1.first) # we can access the instance variable first using the instance name.
print(emp_1.fullname) # we can also access the instance variable first using the fullname
print(emp_1.email) # we can also access the instance variable email using the instance name.


del emp_1.fullname # we can also delete the fullname property for the emp_1 instance.

print(emp_1.first) # we can access the instance variable first using the instance name.
print(emp_1.fullname) # we can also access the instance variable first using the fullname