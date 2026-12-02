# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 21:36:01 2026

@author: Lina D
"""

class Garage:
    def __init__(self, name, cars):
        self.name=str(name)
        self.__cars=int(cars)
        self.__open=False
        self.__moves=0

    def get_cars(self):
        return self.__cars

    def get_moves(self):
        return self.__moves

    def is_open(self):
        return self.__open

    def open_door(self):
        if self.__open:
            print("Already open.")
        else:
            self.__open=True
            print("Door open.")

    def close_door(self):
        if not self.__open:
            print("Already closed.")
        else:
            self.__open=False
            print("Door closed.")

    def __str__(self):
        if self.__open:
            status="open"
        else:
            status="closed"

        return "Garage "+self.name + ": "+str(self.__cars)+" cars, "+status


    def door_ok(self):
        return self.__open

    def space_ok(self, n):
        return self.__cars +n<=6

    def cars_ok(self, n):
        return n<=self.__cars

    def ready_in(self, n):
        return self.door_ok() and self.space_ok(n)

    def can_enter(self, n):
        return self.ready_in(n)

    def enter(self, n):
        if n<=0:
            print("Invalid number.")
        elif not self.door_ok():
            print("Door closed.")
        elif not self.space_ok(n):
            print("Garage full.")
        else:
            self.__cars +=n
            self.__moves +=1
            print("In: "+str(n)+" car(s).")

    def leave(self, n):
        if n<=0:
            print("Invalid number.")
        elif not self.door_ok():
            print("Door closed.")
        elif not self.cars_ok(n):
            print("Not enough cars.")
        else:
            self.__cars -=n
            self.__moves +=1
            print("Out: "+str(n)+"car(s).")

g = Garage("G1", 2)
print(g)          #a
print(g.is_open())
print(g.get_cars())
print(g.get_moves())

g.close_door()
g.open_door()
g.open_door()
print(g)

print(g.can_enter(1))     #b
print(g.can_enter(5))

g.enter(1)
print(g.get_cars())
print(g.get_moves())

g.enter(4)
g.enter(0)
g.leave(10)
g.leave(2)
print(g.get_cars())

g.leave(2)
g.close_door()
g.enter(1)

g.open_door()
g.open_door()
print(g.get_moves())
print(g)
