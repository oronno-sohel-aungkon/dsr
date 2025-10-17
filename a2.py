from abc import ABC, abstractmethod

# create a base class
class Animal(ABC):

    # abstract method
    # should be implemented by all sub-classes
    @abstractmethod
    def move(self):
        pass

# sub classes
class Human(Animal):

    def move(self):
        print("I can walk and run")

class Snake(Animal):

    def move(self):
        print("I can crawl")

class Dog(Animal):

    def move(self):
        print("I can bark")

class Lion(Animal):

    def move(self):
        print("I can roar")

# Driver code
if __name__ == "__main__":
    r = Human()
    r.move()

    s = Snake()
    s.move()

    d = Dog()
    d.move()

    l = Lion()
    l.move()