# Create a CAR CLASS WITH ATTRIBUTES LIKE Brand and model. Then create an instance of this class

class Car:
    # brand = None # Attribute
    # model = None
    total_car = 0
    def __init__(self, brand, model):  # self is a connection line
        self.__brand = brand    # self. means class ke andar ke variables
        self.__model = model
        Car.total_car += 1 # or self.total_car +=1

    def display(self):
        return f"{self.__brand} {self.__model}"
    
    def get_brand(self):
        return self.__brand + "!"
    
    def fuel_type(self):
        return "Petrol or Dieser"
    
    @staticmethod
    def general_description():
        return "Cars are a means of transport"
    
    @property
    def model(self):
        return self.__model
    
myCar = Car("Toyota", "Fortuner") # can also use Car("fortuner", "toyota")

# ADD A METHOD TO THE CAR CLASS WHICH DISPLAYS FULL NAME OF THE CAR(BRAND AND MOMDEL)

print(myCar.display())  

# INHERITANCE
# CREATE AN ELECTRIC CAR CLASS THAT INHEITS FROM CAR CLASS AND HAS AN ADDITIONAL ATTRIBUTE battery_size

class ElectricCar(Car):
    def __init__(self, brand, __, battery_size):
        super().__init__(brand, __)
        self.battery_size = battery_size
    
    def fuel_type(self):
        return "Electric charge"

myTesla = ElectricCar("Tesla", "__ S", "100kWh")
print(myTesla.display())

# ENCAPSULATION
# MODIFY THE CAR CLASS TO ENCAPSULATE THE BRAND ATTRIBUTE, MAKING IT PRIVATE AND PROVIDE A GETTER METHOD FOR IT

# print(myTesla__brand) throws error
print(myTesla.get_brand())

# POLYMORPHISM
# DEMONSTRATE POLYMORPHISM BY DEFINING A METHOD FUEL_TYPE IN BOTH CAR AND ELECTRIC CAR CLASSES BUT WITH DIFFRENT BEHAVIOURS
#Method overloading = same class same method name diffr parameters
#Method overriding = parent and child class same methods 

print(myTesla.fuel_type())
print(myCar.fuel_type())

# CLASS VARIABLE
# ADD A CLASS VARIABLE TO CAR THAT KEEPS TRACK OF HOW MANY CARS ARE CREATED

print(Car.total_car ) # use class to access class variables
print(ElectricCar.total_car)

# No immediate garbage collection in python

#STATIC METHOD: a method of class available to class but not instance of a class
# ADD A STATIC METHOD TO THE CAR CLASS THAT RETURNS A GENERAL DECRIPTION OF A CAR

print(Car.general_description())
print(myCar.general_description())

# Property decorator: use a property decorator to make teh model attribute read only

print(myCar.model)

# CLASS INHERITANCE AND isinstance() FUNCTION
# CHECK IF myTesla is an instance of Car and ElectricCar

print(isinstance(myTesla, Car))
print(isinstance(myTesla, ElectricCar))

# MULTIPLE INHERITANCE
# CREATE TWO CLASSES BATTERY AND ENGINE AND LET THE ELECTRIC CAR CLASS INHERIT FROM BOTH DEMONSTRATING MULTIPLE INHERITANCE

class Battery:
    def batteryInfo(self):
        return "this is battery"

class Engine:
    def engineInfo(self):
        return "this is engine"

class eCar(Battery, Engine, Car):
    pass

newTesla = eCar("tesla", "model S")
print(newTesla.batteryInfo())
print(newTesla.engineInfo())