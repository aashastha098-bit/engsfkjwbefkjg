from abc import ABC, abstractmethod

#abstract class
class Animal(ABC):
    def move(self):
        pass

#sub classes
class Human(Animal):

    def move(self):
        print("I am the Superior Race(not black tho)")

class Snake(Animal):

    def move(self):
        print("I can crawl beach")

class Dog(Animal):

    def move(self):
        print("I can lick the best(females love me)")

class Lion(Animal):

    def move(self):
        print("I am IRONMAN")

#Driver code
R = Human()
R.move()

S = Snake()
S.move()

D = Dog()
D.move()

L = Lion()
L.move()

