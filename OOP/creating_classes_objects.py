class Dog:
    def __init__(self, name, breed): # Constructor
        self.name = name
        self.breed = breed
    
    def bark(self): # Metodo ladrar
        print("whoof whoof")
        
dog1 = Dog("Bruce", "Scottish Terrier")
dog1.bark()
print(dog1.name)
print(dog1.breed)