




full_name= input("Please enter your first name and last name")
space=full_name.find(" ")
first_name=full_name[:space]
last_name=full_name[space+1:]
Final_firstname= first_name.capitalize()
Final_lastname= last_name.capitalize()
print("Hello", Final_firstname, Final_lastname)
