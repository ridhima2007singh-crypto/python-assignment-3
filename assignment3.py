# Q1. Difference between Method Overriding and Method Overloading

'''Ans:- Method Overriding is between the parent and the child class. In this the child class redefines the method of parent class but the method and the parameter names are same where as in Method Overloading python doesn't support it like jawa and c++ does but similar activites can be performed using the default parameters or arguments and also in this the method names are same but there are different no. of parameters'''

# Method Overriding
class Animal:
    def sound(self):
        return "Some generic sound"

class Dog(Animal):
    def sound(self):      
        return "Bark"

obj = Dog()
print(obj.sound())   


# Method Overloading
class MathOps:
    def add(self, a, b=0, c=0):
        return a + b + c

m = MathOps()
print(m.add(1))       
print(m.add(1,2))    
print(m.add(1,2,3))

# Q2. Describe the role and types of constructors in Python with a suitable example.


'''Ans:- Constructors are special methods which is used for initializing the object when we create it. The most commonly used constructor is __init__ , it sets up initial values for the variable. It helps in  in defining how objects start. It also improvesreliability and clarity.

There are two types of constructors:-
1) Default
2) Parameterized '''

class Person:
    def __init__(self):
        self.name = "Ridhima"
        self.age = "18"
    
    def show(self):
        print(f"Name:- {self.name}")
        print(f"Age:- {self.age}")

student= Person()
student.show()


class Person2:
    def __init__(self,name,age):
        self.n = name
        self.a = age
    
    def show(self):
        print(f"Name:- {self.n}")
        print(f"Age:- {self.a}")

student= Person2("Ridhima",18)
student.show()