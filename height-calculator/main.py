father_height = int(input("Enter your father's height: "))
mother_height = int(input("Enter your mother's height: "))

gender = input("Are you a male or female? ").lower()

if gender == "male":
    potential_height = str(( father_height + mother_height + 13 ) / 2)
    print("Your potential height is " + potential_height)
elif gender == "female":
    potential_height = str(( father_height + mother_height - 13 ) / 2)
    print("Your potential height is " + potential_height)
else:
    print("This gender is unrecognized!")