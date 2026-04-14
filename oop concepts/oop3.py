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
        self.pay = int(self.pay * self.raise_amount)
    
    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount # we are using the class variable raise_amount to set the raise amount for all instances of the class.

    @classmethod
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split('-') # we are splitting the string into three parts and assigning them to the variables first, last and pay.
        return cls(first, last, pay) # we are returning an instance of the class using the cls parameter. We are passing the first, last and pay variables as arguments to the __init__ method of the class.
    
    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6: # we are checking if the day is a weekend or not. If it is a weekend, we return False, otherwise we return True.
            return False
        return True
# class methods are methods that are bound to the class and not the instance of the class. 
# They can be called on the class itself or on an instance of the class. 
# They are defined using the @classmethod decorator and take cls as the first parameter instead of self.
# they can also be used as alternative constructors for the class. because it does not support constructor overloading.


emp_1 = Employee("John", "Doe", 50000)
emp_2 = Employee("Jane", "Smith", 60000)

emp_str_1 = 'John-Doe-50000'
emp_str_2 = 'Jane-Smith-60000'

new_emp_1 = Employee.from_string(emp_str_1) # we are creating an instance of the class using the from_string class method.
new_emp_2 = Employee.from_string(emp_str_2)

print(new_emp_1.email)
print(new_emp_2.email)



import datetime
my_date = datetime.date(2024, 6, 1)
print(Employee.is_workday(my_date)) # we are calling the is_workday static method using

# static methods are used when it is not affecting the class or instance in any way.
# class methods are used when it is affecting the class in some way