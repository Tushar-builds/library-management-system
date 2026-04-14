class Employee:
    raise_amount = 1.04
    num_of_emps = 0

    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first+ '.' + last + '@gmail.com'
        Employee.num_of_emps += 1 # we are using the class variable num_of_emps to keep track of the number of employees created.

    def fullname(self):
        return '{} {}'.format(self.first,self.last)
    
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount) #we are using self.raise_amount instead of Employee.raise_amount because we want to allow the possibility of changing the raise amount for a particular instance of the class. )
    


emp_1 = Employee("John", "Doe", 50000)
emp_2 = Employee("Jane", "Smith", 60000)

print(emp_1)
print(emp_2)

print(Employee.raise_amount) # we can access the class variable using the class name.
emp_1.raise_amount = 1.05 # we can change the class variable for a particular instance of the class.
print(emp_1.raise_amount) # we can also access the class variable using the instance name 
print(emp_2.raise_amount)

print(emp_1.__dict__) # we can see the instance variables of the emp_1 instance.
print(Employee.__dict__) # we can see the class variables of the Employee class.


print(Employee.num_of_emps) # we can access the class variable num_of_emps using the class name.