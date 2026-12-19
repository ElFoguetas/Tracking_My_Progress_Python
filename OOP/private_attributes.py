class User:
    def __init__(self, user, email, password):
        self.user = user
        self.__email = email # Using a double underscore we can create a private attribute
        self.password = password
        
    def clean_email(self): # This is the correct way to a access a private attribute
        return self.__email.lower().strip()
        
    def say_hi_to_user(self, name):
        print(f"Sending message from {self.user} to {name.user}")
        
user_1 = User("Foguel", "foguel@gmail.com", "123")
print(user_1.clean_email())