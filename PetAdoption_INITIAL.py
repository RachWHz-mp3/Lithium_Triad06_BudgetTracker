'''
ABSTRACT CLASS:
----------
Pet 
- name 
- species
- price (float)

+sound
+eat
----------
Owner
+pets : list 
- name
- ID
- money

+check_price(pet)
+buy_pet(pet, ID, money)
'''
from abc import ABC, abstractmethod

class Pet(ABC):
  @abstractmethod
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

  @name.setter
  def name(self, new_name):
    self.__name = new_name

  # Setter
  @species.setter
  def species(self, new_species):
    self.__species = new_species

  @price.setter
  def price(self, new_price):
    self.__price = new_price

# Dog Subclass
class Dog(Pet): 
  def __init__(self, name, species, price):
    self.__name = name 
    self.__species = species
    self.__price = price

  def trick(self):
    return(f"{self.__name} barks and shakes your hand!")

  def feed(self):
    return(f"{self.__name} is eating dog food.") 

# Cat Subclass
class Cat(Pet): 
  def __init__(self, name, species, price):
    self.__name = name 
    self.__species = species
    self.__price = price

  def trick(self):
    return(f"{self.__name} barks and shakes your hand!")

  def feed(self):
    return(f"{self.__name} is eating dog food.") 

# Owner Class
class Owner:
  def __init__(self, name, budget):
    self.pets = []
    self.__name = name
    self.__budget = budget

  def check_price(self, pet):
    return(f"{pet.name} is P{pet.price}")
  
  def adopt_pet(self, pet):
    self.__budget -= pet.price
    return(f"Congrats! {pet.name} is now your pet!")

  # Getters
  @property
  def name(self):
    return self.__name 
  
  @property 
  def budget(self):
    return self.__money
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name 

  @budget.setter
  def budget(self, budget):
    self.__budget = budget
