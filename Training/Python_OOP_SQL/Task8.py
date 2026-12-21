# CompositionCreate Car containing an Engine object. 
# Car should use composition instead of inheriting from Engine.

class Engine:
    def __init__(self,hp):
        self.hourse_power = hp

class Car:
    def __init__(self,model,engine):
        self.model = model
        self.engine = engine

    def display(self):
        print("Hourse power: ",self.engine.hourse_power)
        print("Model: ",self.model)

e1 = Engine(200)

c1 = Car('Toyota',e1)
c1.display()