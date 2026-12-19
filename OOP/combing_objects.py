class Dog:
    def __init__(self, name, breed, owner): # Constructor
        self.name = name
        self.breed = breed
        self.owner = owner
    
    def bark(self): # Bark Method
        print("whoof whoof")
        
class Owner: # Owner class (part of Dog class)
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number
        
owner_1 = Owner("Foguel", "Calle caracol 123", "111-222")
dog1 = Dog("Bruce", "Scottish Terrier", owner_1)
dog1.bark()
print(dog1.name)
print(dog1.breed)
print(dog1.owner.name) # Through a class I can access the content from another obviouly if its combined