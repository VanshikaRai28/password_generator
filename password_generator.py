import random as r #The random module is a built-in Python library used to generate pseudo-random numbers and make random selections from sequences like lists or strings.
import string as s #The string module is a built-in Python library that provides ready-made collections of common characters (like alphabets, digits, and symbols) alongside helper tools for text formatting.
def password_generator(min_length,numbers=True,special_characters=True):
    letters= s.ascii_letters  #creating a variable which stores all the 52 letters i.e. upper case and lowercase
    digits=s.digits #creating a variable which stores all the 10 digits
    special=s.punctuation #creating a variable which stores all the special characters
    characters=letters #creating a variable which stores all the digits,letters and punctuation as per the given argument in function calling
    if numbers:
        characters+=digits #if numbers = true then characters will store all the digits as well
    if special_characters:
        characters+=special #if special = true then characters will store all the punctuation as well
    password="" #creating a variable which will store the password generated it will get the password characters one by one
    meet_criteria=False #creating a variable for loop condition
    has_number=False #variable to store boolean valur whether the password contains digits or not
    has_special=False #variable to store boolean valur whether the password contains special characters or not
    while not meet_criteria or len(password)<min_length: #while not meet_criteria or len(password) < min_length: means: "Keep repeating the loop as long as the password does not meet the requirements OR the password is still too short."
#The loop will only stop running once both conditions are satisfied—meaning the password has reached the minimum length and includes all required character types.
        new_char=r.choice(characters)#random.choice() is a built-in function from Python's random module that picks and returns one random item from a non-empty sequence (such as a string, list, or tuple).
        password+=new_char #password will add new_char every time
        if new_char in digits:
            has_number= True #checks whether the new char is digit or not ,hence has_numbers will get a true value
        elif new_char in special: #checks whether new char is a special character or not hence has_special will get a true value
            has_special=True
        meet_criteria =True #it is method where a variable is firstly assigned a true value and then according to the codition it will get a false value
        if numbers:#suppose the user gives false value to numbers then digits will never get added to password therefore meet_criteria must have true value and if numbers = true then meet_criteria wil get the value has_numbers will have
             meet_criteria =has_number
        if special_characters:#suppose the user gives false value to specia;_charaters then special will never get added to password therefore meet_criteria must have true value and if special_characters = true then meet_criteria wil get the value has_specials will have
            meet_criteria =meet_criteria and has_special #meet_criteria will get the boolean value according to the and operator i.e. it will only get true value only when both of them are true
    return password 
min_length=int(input("enter the minimum length:"))
has_number= input("do u want to have numbers in your password(y/n)").lower()=="y" #this is going to get a boolean value
has_special =input("do u want to have special characters(y/n)").lower() =="y"

    
print("the generated password is",password_generator(min_length,has_number,has_special))

