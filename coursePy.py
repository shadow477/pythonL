import os
import shutil
import numpy as np
import zlib
# #Indexing
# name = "bro code!"

# #if(name[4].islower):
#   #  name = name.capitalize()

# first_name = name[:3].upper() # [] used to say which index, upper makes it capital lower makes its not capital
# last_name = name[4:].lower()
# last_element = name[-1] # negative index go backwards so -1 one would be th last letter or index

# print(first_name)
# print(last_name)
# print(last_element)

#how functions work

# def example(x,y):
#     burger = x*y
    
#     return burger

# print(example(3,4))
#argument 

# def hello(first, middle, last):
#     print("hello "+first+" "+middle+" "+" "+last)

# hello(first= "bro", middle = "burger", last = "yellow") order does not matter

# nested functions
#print(round(abs(float(input("Enter a number: "))))) # basically you can spam code very cool imo will use

#arg parameters
#adds everything to a tuple
# def add(*stuff):   # does not need to agr can me whatevr name, so what this function allows is i can add whater amount stuff i want to sum, i in arg means variable in arg meaning whatevr is passed through +0, so it will add everything in the input statement 
#     sum= 0
#     stuff = list(stuff)
#     stuff[0] = 0  # allows me to change what the user entered, in this exammple being the first index or index 0 
#     for i in stuff:
#         sum += i + sum
#     return sum
    

# print(add(1,2,3))

#kwargs adds it to a dictionary

# def hello(**kwargs):
# #   print("hello "+ kwargs["first"]+' '+kwargs['last']
#     print("Hello", end=" ")  
#     for key,value in kwargs.items(): #key gets rid of all useless stuff like first and "" just everything inside of the quotes
#         print(value, end=" ")

# hello(first= "bro", middle = "burger", last = "yellow") 

#str format

# animal = 'cow'
# item = 'moon'

# print(f'The {item} jumped over the {animal}')

# path =  '/Users/shadow/Downloads/project/burg.text'

# check if its a file or a diretory and if it exist
# if os.path.exists(path):
#     print("The location exist")
#     if os.path.isfile(path):
#         print("that is a file")
#     elif os.path.isdir(path):
#         print("it is a directory")
# else: 
#     print("it does not exist")

#How to write on a file

# try: 
#     with open(path) as file:
#         print(file.read())
# except FileNotFoundError: 
#     print("Not a file")

#How to write on a file
# with open('/Users/shadow/Downloads/project/text.txt','a') as file:
#     file.write("your mom")
#     file.write("you mome 2")
    
# class Car: 

#     def __innit(self ,make, model, year, colour):
#         self.make = make
#         self.model = model
#         self.colour = colour
#         self.year = year
        
    
#     def drive(self):
#         print('This car is driving')
    
#     def stop(self):
#         print("this car is is stopped")



# car_1= Car('toyota','camry' ,'2001', 'blue' )

# print(car_1.make)
# print(car_1.colour)
# print(car_1.year)
# print(car_1.model)

alpha = "abcdefghijklmnopqrstuvwxyz"
word = input('Enter word: ')
secret_word = input("Enter secret pass: ")
final3 = []

def xor_encrypt_decrypt(text, key):
    key_repeated = (key * (len(text) // len(key) + 1))[:len(text)]
    result = ''.join(chr(ord(c) ^ ord(k)) for c, k in zip(text, key_repeated))
    return result

# Perform XOR encryption
encrypted_text = xor_encrypt_decrypt(word, secret_word)

# Convert encrypted text to hexadecimal representation
hex_encrypted = ''.join(format(ord(c), '02x') for c in encrypted_text)

# Perform XOR operation on the hexadecimal representation
final1 = xor_encrypt_decrypt(hex_encrypted, secret_word)

# Convert the final encrypted text to hexadecimal
hex_encrypted2 = ''.join(format(ord(c), '02x') for c in final1)

# Add the hex values to final3
for i in range(len(hex_encrypted2)):
    final3.append(hex_encrypted2[i])

print(final3)

# Compress final3 by joining the list into a string and then compressing
compressed_final3 = zlib.compress(''.join(final3).encode('utf-8'))

# Print the compressed data
print(f"Compressed final3: {compressed_final3}")









