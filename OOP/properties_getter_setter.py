class User:
    def __init__(self, user, email, password):
        self.user = user
        self._email = email 
        self.password = password
        
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, new_email):
        if "@" in new_email:
            self._email = new_email

user_1 = User("Foguel", "foguel@gmail.com", "123")
print(user_1.email)
user_1.email = "foguetas@gmail.com"
print(user_1.email)