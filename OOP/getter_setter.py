class User:
    def __init__(self, user, email, password):
        self.user = user
        self._email = email 
        self.password = password
        
    def get_email(self): # Creating a getter Method
        return self._email
    
    def set_email(self, new_email): # Creating a stter method
        if "@" in new_email:
            self._email = new_email
        else:
            print("No valid Email given")

user_1 = User("Foguel", "foguel@gmail.com", "123")
print(user_1.get_email())
user_1.set_email("foguetas@gmail.com")
print(user_1.get_email())