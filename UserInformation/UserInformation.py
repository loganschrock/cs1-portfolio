#UserInformation.py


"""This program will write a class using the users first name, last name, 
street address, town, state, and email address. It will then display the class
and ask the user if they want to stop. The user can enter as many as they need
until they enter stop."""



class UserInformation:
    "UserInformation will store all of the user entered information."
    
    
    def __init__(self, first_name, last_name, address, town, state):
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.town = town
        self.state = state
    
    
    def DisplayName(self):
        self.first_name = self.first_name.upper()
        self.last_name = self.last_name.upper()
        print(f"{self.last_name}, {self.first_name}")
        
        
    def DisplayAddress(self):
        self.address = self.address.upper()
        self.town = self.town.upper()
        self.state = self.state.upper()
        print(f"{self.address}\n{self.town}, {self.state}")


user_num = 0
user_stop = input("Enter STOP to end. Press any key + ENTER to continue.")
user_stop = user_stop.upper()
while user_stop != "STOP":
    user_num += 1
    first_name = input("Enter your first name:")
    last_name = input("Enter your last name:")
    address = input("Enter your street address:")
    town = input("Enter your town:")
    state = input("Enter your state:")
    print()
    
    user_list = UserInformation(first_name, last_name, address, town, state)
    print(f"User {user_num}:")
    
    user_list.DisplayName()
    
    user_list.DisplayAddress()
    
    print()
    print()
    
    user_stop = input("Enter STOP to end. Press any key + ENTER to continue.")
    user_stop = user_stop.upper()






