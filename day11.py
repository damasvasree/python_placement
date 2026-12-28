'''
class Details:
    name = "not given"
    rollno = 0
    dept = "not given"
    marks = 0
    mobile_number = 0
    def depta(self):
        self.marks=int(input("Enter the mark: "))
        self.name=input("Enter name: ")
        self.dept=input("Enter dept: ")
        self.mobile_number=int(input("Enter MB: "))
s1=Details()
s2=Details()
s3=Details()

s1.depta()
print(s1.name)
s2.depta()
print(s2.marks)

class Detail:
    name = "Not given"
    rollno = 0
    dept = "Not given"
    def display(self):
        print(self.name,self.rollno)
    def gettingValues(self,n,r):
        self.name=n
        self.rollno=r
    def __init__(self,n,r):
        self.name=n
        self.rollno=r

s1=Detail("Damas",24)
s2=Detail()

s1.display()
s2.display()

s1.gettingValues("Damas",24)
print(s1.name)

s2.display()
s2.gettingValues("Sree",20)
print(s2.name)

'''
import copy
class Detail:
    name=""
    rollno=0
    def __init__(self,n,r):
        self.name=n
        self.rollno=r
s1=Detail("Damas",22)
s2=copy.copy(s1)
print(s1.name,s1.rollno)
print(s2.name,s2.rollno) 
    
    
