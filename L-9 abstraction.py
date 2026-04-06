#abstraction

class Animal():
    def move(self):
        pass
    
class Dog(Animal):
    def move(self):
        print("I can run")
        
        
class Snake(Animal):
    def move(self):
        print("I can slither")
        
        
class Human(Animal):
    def move(self):
        print("I can walk and run")
        
        
class Tortoise(Animal):
    def move(self):
        print("I can crawl")
        
d=Dog()
d.move

s=Snake()
s.move

h=Human()
h.move

t=Tortoise()
t.move