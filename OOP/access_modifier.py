class User:
    def __init__(self, user, email, password):
        self.user = user
        self._email = email # With this notation we can know that we dont have to use this attribute outside of the class
        self.password = password
        
    def clean_email(self): # This is the correct way to a access a protected attribute
        return self._email.lower().strip()
        
    def say_hi_to_user(self, name):
        print(f"Sending message from {self.user} to {name.user}")
        
user_1 = User("Foguel", "foguel@gmail.com", "123")
print(user_1.clean_email())