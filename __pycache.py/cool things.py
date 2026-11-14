import random 

name = input("What is your name?  ") 

if name == "somethig":
    year_of_birth = input("What year were you born in? ")
    
    if year_of_birth <= "2008":
        email = "@gmail.com" 
        random_num = random.choice("1234567890")
        
        print(name + year_of_birth + random_num + email)
    else:
        print("age to small plese try again")

