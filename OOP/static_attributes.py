class User:
    user_count = 0
    
    def __init__(self, username, email):
        self.username = username
        self.email = email
        User.user_count += 1
        
    def display(self):
        print(f"Username: {self.username}, Email: {self.email}")
        
user_1 = User("Foguetas", "foguel@gmail.com")
user_2 = User("Ale Villareal", "TheWawas@gmail.com")

print(User.user_count)