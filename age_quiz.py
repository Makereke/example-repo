#Requesting user's age and storing it as an integer
age = input("Please enter your age")
#Assume entered age is 17
age = 17
int_age = int(age)
if int_age > 100:
    print("Sorry, you're dead")
elif int_age >= 40:
    print("You're over the hill")
elif int_age >= 60:
    print("Enjoy your retirement")
elif int_age <= 13:
    print("You qualify for the kiddie discount")
elif int_age <= 13:
    print("Congrats on your 21st")
elif int_age == 21:
    print("Congrats on your 21st")
else:
    print("Age is but a number")