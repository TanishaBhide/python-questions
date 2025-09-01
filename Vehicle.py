class Vehicle:
    def __init__(self,mileage,max_speed,name):
        self.mileage=mileage
        self.max_speed=max_speed
        self.name=name

class Bus(Vehicle):
    pass
bus1=Bus(20,200,"Volvo")
print(bus1.max_speed)
print(bus1.mileage)
print(bus1.name)