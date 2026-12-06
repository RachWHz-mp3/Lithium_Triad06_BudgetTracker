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
    return(f"Congrats! {pet.name} is now your pet!\nNew budget: P{self.__budget}")
    
  # Getters
  @property
  def name(self):
    return self.__name 
  
  @property 
  def budget(self):
    return self.__budget
  
  # Setters
  @name.setter
  def name(self, new_name):
    self.__name = new_name 

  @budget.setter
  def budget(self, new_budget):
    self.__budget = new_budget

# Pet Inventory 
Cat1 = Cat("Benedict", "Egyptian Mau", 5000)
Cat2 = Cat("Edward", "Calico", 1500)
Cat3 = Cat("Kim", "Ragdoll", 90000)
Dog1 = Dog("Jess", "Siberian Husky", 30000)
Dog2 = Dog("Nino", "Belgian Malinois", 30000)
Dog3 = Dog("Miguel", "Pomeranian",10000)

Pet_Inventory = [Cat1, Cat2, Cat3, Dog1, Dog2, Dog3]

# Main Interface
'''
1) Sign in 
2) Certificate
3) Browse pets
4) Exit
'''

def Main():
  while True: 
      
      print("=======PETCARE=======\n")
      print("1. Sign in")
      print("2. Print Adoption Certificate")
      print("3. Browse pets")
      print("4. Exit\n")

      choice = str(input("Please make a selection: "))

      if choice == "1":
        print("\nPlease follow the steps to set up your account.")
        name = str(input("What's your name?\n:: "))

        while True:
          try: 
            budget = int(input("\nPlease input your budget for this experience.\n:: "))

            if 0 <= budget < 1500: 
              print("You are unable to afford the pets in our shop. Please return when you have at least P1500.\n")
              continue 

            elif budget >= 1500:
              User = Owner(name, budget)
              print("\n________________________________________")
              print(f"Welcome, {User.name}!\nBudget Remaining: P{User.budget}")
              print("________________________________________\n")
              break

            else:
              print("Invalid input. Please try again.")
              continue

          except ValueError: 
            print("Please input a valid datatype.")
            continue

      elif choice == "2":
        print("")
        # Print all pets in User.pets; if none, print "You have no adopted pets"
        pass 

      elif choice == "3":
        i = 1
        print("\n=====PET INVENTORY=====")
        print("NAME — SPECIES — PRICE\n")
        for Pets in Pet_Inventory:
          print(f"{i}. {Pets.name} - {Pets.species} - {Pets.price}")
          i += 1

      elif choice == "4":
        print("Thank you for choosing PETCARE! See you soon!")

Main()

        
    


