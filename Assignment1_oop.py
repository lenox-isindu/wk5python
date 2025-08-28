
class Laptop:
    def __init__(self, brand, model, ram, battery):
        self.brand = brand
        self.model = model
        self._ram = ram           
        self.__battery = battery  #here i made this private also for the ram s practice of encapsulation


                # here is where i have the methords within the class


    def get_battery(self):
        return f"{self.__battery}% left"

    def check_specs(self):
        return f"{self.brand} {self.model} with {self._ram}GB RAM"


                  # This class gaminglaptop inherits from the super class laptop
class GamingLaptop(Laptop):
    def __init__(self, brand, model, ram, battery, gpu):
        super().__init__(brand, model, ram, battery)
        self.gpu = gpu

               #here we i  have another methord hat now will override the previous check_specs funcion
    def check_specs(self):
        return f"{self.brand} {self.model} - {self._ram}GB RAM + {self.gpu} GPU"


          # a sample of the output
normal_laptop = Laptop("Dell", "XPS", 16, 100)
gaming_laptop  = GamingLaptop("hp", "elitebook", 32, 100, "RTX 4070")

print(normal_laptop.check_specs())   
print(gaming_laptop.check_specs())   
