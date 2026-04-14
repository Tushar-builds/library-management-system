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


class Developer(Employee):
    raise_amount = 1.10 # we are changing the raise amount for the Developer class. This will not affect the raise amount for the Employee class.
    def __init__(self,first,last,pay,prog_lang):
        super().__init__(first,last,pay) # we are using the super() function to call the __init__ method of the Employee class. This will allow us to initialize the first, last, pay and email attributes of the Developer class.
        self.prog_lang = prog_lang # we are adding a new attribute prog_lang to the Developer class.


class Manager(Employee):
    def __init__(self,first,last,pay,employees=None):
        super().__init__(first,last,pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self,emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self,emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname())


dev_1 = Developer("John", "Doe", 50000, "Python")
dev_2 = Developer("Jane", "Smith", 60000, "Java")

mgr_1 = Manager("Alice", "Johnson", 90000, [dev_1])
print(mgr_1.email)
mgr_1.add_emp(dev_2)
mgr_1.remove_emp(dev_1)
mgr_1.print_emps()



print(isinstance(mgr_1, Manager)) # we are checking if mgr_1 is an instance of the Manager class. This will return True.
print(isinstance(mgr_1, Employee)) # we are checking if mgr_1 is an instance of the Employee class. This will return True because the Manager class is inheriting from the Employee class.
print(isinstance(mgr_1, Developer)) # we are checking if mgr_1 is an instance of the Developer class. This will return False because the Manager class is not inheriting from the Developer class.


print(issubclass(Developer, Employee)) # we are checking if the Developer class is a subclass of the Employee class. This will return True because the Developer class is inheriting from the Employee class.
print(issubclass(Manager, Employee)) # we are checking if the Manager class is a subclass of the Employee class. This will return True because the Manager class is inheriting from the Employee class.
print(issubclass(Manager, Developer)) # we are checking if the Manager class is a subclass of the Developer class. This will return False because the Manager class is not inheriting from the Developer class.


print(dev_1.email)
print(dev_1.prog_lang)
print(dev_2.email)
print(dev_2.prog_lang)

#print(help(Developer)) # we can see that the Developer class is inheriting from the Employee class. We can see that the Developer class has access to all the methods and attributes of the Employee class.
