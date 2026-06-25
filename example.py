# write a program that helps to create an objects for class Cars
# BMW, HONDA, TOYOTA, Mercedes, Mazda, 

class Cars():
    # constructor 

    # attributes of a given class
    def __init__(self, model, wheels, shape ):
        self.model = model
        self.wheels = wheels
        self.shape = shape

    # behaviors / methods
    def print_car_model(self):
        print(f"The car model is {self.model}")
    
    def number_of_wheel(self):
        return f"The car {self.model} has more stability because it has {self.wheels} wheels"
    
# create an object of class Cars
bmw = Cars("BMW", 4, "Streamlined")
toyota = Cars("Porsche", 4, "Streamline")
audi = Cars("Audi A3", 4, "Streamlined")

# call the other functions
bmw.print_car_model()
toyota.print_car_model()
audi.print_car_model()
print()
bmw.number_of_wheel()

