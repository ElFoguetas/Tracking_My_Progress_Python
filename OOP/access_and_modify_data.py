class User:
    def __init__(self, user, email, password):
        self.user = user
        self.email = email
        self.password = password
        
    def say_hi_to_user(self, name):
        print(f"Sending message from {self.user} to {name.user}") # I can access the data from the same class but from a different object
        
user_1 = User("Foguel", "foguel@gmail.com", "123")
user_2 = User("Ale", "ale@warning.com", "abc")
user_1.say_hi_to_user(user_2)
