#parent class
class Person():
    def __init__ (self,firstname,lastname,id):
        self.firstname=firstname
        self.lastname=lastname
        self.id=id
        
    def display(self):
        print(self.firstname,self.lastname,self.id)
        

#child class

class Student(Person):
    def __init__ (self,firstname,lastname,id,grade,year):
        #super(accessing parent class)
        super().__init__ (firstname,lastname,id)
        self.grade=grade
        self.year=year
        
        
obj1=Student("Mahek","Panchal",1234,12,2026)
obj2=Student("Krishiv","Panchal",9,2842,2025)
obj1.display()
print(obj1.year)

class Engineer(Person):
    def __init__(self,firstname,lastname,id,degree,field):
        super().__init__(firstname,lastname,id)
        self.degree=degree
        self.field=field
        
e1=Engineer("Mahek","Panchal",1234,"btech","ai engineering")
e1.display()
print(e1.degree)