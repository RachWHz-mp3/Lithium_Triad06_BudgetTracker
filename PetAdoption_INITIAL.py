from abc import ABC, abstractmethod

class Pet(ABC):
  def __init__(self, name, species, price):
    self.__name = name 
    self.__species = species
    self.__price = price

  @abstractmethod
  def trick(self):
    pass

  @abstractmethod
  def feed(self):
    pass
  
  # Getters
  @property 
  def name(self):
    return self.__name

  @property
  def species(self):
    return self.__species

  @property 
  def price(self):
    return self.__price
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name

  @species.setter
  def species(self, new_species):
    self.__species = new_species

  @price.setter
  def price(self, new_price):
    self.__price = new_price

# Dog Subclass
class Dog(Pet): 
  def __init__(self, name, species, price):
    super().__init__(name, species, price)

  def trick(self):
    return(f"{self.__name} barks and shakes your hand!")

  def feed(self):
    return(f"{self.__name} is eating dog food.") 

# Cat Subclass
class Cat(Pet): 
  def __init__(self, name, species, price):
    super().__init__(name, species, price)

  def trick(self):
    return(f"{self.__name} meows and rolls on the ground!")

  def feed(self):
    return(f"{self.__name} is eating tuna.") 

# ID Class
class ID:
  def __init__(self, name):
    self.__name = name

  def display_details(self):
    return(f"\n===PETCARE ID===\nName: {self.__name}")
  
  # Getter
  @property
  def name(self):
    return self.__name 

  # Setter
  @name.setter
  def name(self, new_name):
    self.__name = new_name


# Owner Class
class Owner:
  def __init__(self, name, budget, ID):
    self.pets = []
    self.__name = name
    self.__budget = budget
    self.__ID = ID 

  def check_price(self, pet):
    return(f"{pet.name} is P{pet.price}")
  
  def adopt_pet(self, pet):
    self.__budget -= pet.price
    return(f"Congrats! {pet.name} is now your pet!\nNew budget: P{self.__budget}")
    
  # Getters
  @property
  def name(self):
    return self.__name 
  
  @property 
  def budget(self):
    return self.__budget
  
  @property 
  def ID(self):
    return self.__ID
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name 

  @budget.setter
  def budget(self, new_budget):
    self.__budget = new_budget

  @ID.setter
  def ID(self, new_ID):
    self.__ID = new_ID

# Pet Inventory 
Cat1 = Cat("Benedict", "Egyptian Mau", 5000)
Cat2 = Cat("Edward", "Calico", 1500)
Cat3 = Cat("Kim", "Ragdoll", 90000)
Dog1 = Dog("Jess", "Siberian Husky", 30000)
Dog2 = Dog("Nino", "Belgian Malinois", 30000)
Dog3 = Dog("Miguel", "Pomeranian",10000)

# Main Interface
'''
1) Sign in 
2) ID creation
3) Certificate
4) Browse pets
'''

def Main():
 pass 
