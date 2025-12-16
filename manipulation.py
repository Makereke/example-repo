#Requesting a user to enter a sentance
str_manip1 = input("Please enter a sentance")
str_manip = "Python seems to be not as bad as I thought"
print(f"{str_manip}")

#Calculating the length of the sentance
print(len("Python seems to be not as bad as I thought"))

#Replacing last letter in a string with '@'
str_manip_new = str_manip.replace("t", "@")
print(str_manip_new)

#Printing the last 3 characters in the string
print(str_manip[41:38:-1])

#Creating a 5-letter word with the first three and last two characters in a string
five_letter_word = str_manip[0:3] + str_manip[-2:]
print(f"{five_letter_word }")

