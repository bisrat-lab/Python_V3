# print("Try programiz.pro")
# for i in range(1,5):
#     for j in range(i):
#         print( "*" , end= "")
#     print()

# for i in range(1,5):
#     for j in range(1,5):
#         print( "*" , end= "")
#     print()
#1
# sentence  = input("Enter the word: ")
# word = sentence.split(" ")
# print(len(word))

#2
# word  = input("Enter the word: ")
# count = int(input(" how many times do u repet: "))
# while count > 0:
#   print(word)
#   count -= 1
  
# for num  in word:
    #  print(word)
# 3    
# word  = input("Enter the word: ")
# vowels = ["a", "e", "i" , "o", "u"]
# count = 0
# for char in word.lower():
#   if char in vowels:
#         count+=1
# print(count)

#====================4
#  Weak: Less than 6 characters
#  Medium: 6-10 characters, only letters
#  Strong: More than 10 characters and contains letters and numbers

# passs = input("Enter the password: ")
# length = len(passs) 

# if length  < 6:
#     print("Weak")
# elif length >= 6 and length <=10 and passs.isalpha():
#     print("Medium")
# elif length < 10 and passs.isalpha() and passs.isdigit():
#     print("Strong")

# 5.  Write a program that prints numbers from 1 to 50, but:
# If the number is divisible by both 3 and 5, print "FizzBuzz"
# If divisible by only 3, print "Fizz"
# If divisible by only 5, print "Buzz"
# Otherwise, print the number
# for n in range(1, 51):
#     if(n % 3 == 0 and n% 5==0):
#         print( n, " FizzBuzz")
#     elif(n% 3==0):
#         print(n , " Fizz")
#     elif(n % 5==0):
#         print(n, " Buzz")
#     else:
#         print(n)


# Write a program that calculates the sum of numbers in a range, but:
#      - Ask user for start and end numbers
#      - Skip numbers divisible by 4
#      - Stop adding if sum exceeds 100
#      - Print each number being added
    
# start = int(input("Enter the start: "))
# end = int(input("Enter the end: "))
# total = 0

# for n in range(start, end +1):
#     if(n % 4 ==0):
#         continue
#     if(total + n > 100):
#         break
#     total+=n
#     print(total)
# print("Final Sum:", total)

# 7.  Write a program that calculates a student's final grade based on:
#      If attendance is below 75%, automatic F
#          Otherwise, if score >= 90: A
#          If score >= 80: Check if attendance >= 90% for A-, else B+
#          If score >= 70: C
#          If score >= 60: D
#          Below 60: F
# attendance = float(input("Enter attendance percentage: "))
# score = float(input("Enter exam score: "))
# if attendance < 75:
#     print("F")
# else:
#     if score >= 90:
#         print("A")
#     elif score >= 80:
#         if attendance >= 90:
#             print( "A-")
#         else:
#             print("B+")
#     elif score >= 70:
#         print("C")
#     elif score >= 60:
#         print("D")
#     else:
#         print("F")

# 8. Write a program that converts temperature between Celsius and Fahrenheit. Ask the user which conversion they want (C to F or F to C), then ask for the temperature. If they enter an invalid choice, keep asking until valid.
# Formulas:
# F = (C × 9/5) + 32
# C = (F - 32) × 5/9


# temp = float(input("Enter temperature value: "))

# temp_type = ""
# while temp_type != '1' and temp_type != '2':
#     temp_type = input("Invalid choice. Enter 1 to convert C to F, 2 to convert F to C: ")   
# if temp_type == '1':
#     converted = (temp * 9/5) + 32
#     print(f"{temp}°C is {converted}°F") 
# else:
#     converted = (temp - 32) * 5/9
#     print(f"{temp}°F is {converted}°C")

# 9. Write a program that takes a sentence as input and replaces all vowels (a, e, i, o, u) with asterisks (*). Keep the case of other letters unchanged.
# Example Input: "Hello World"
# Example Output: "H*ll* W*rld"

sentence = input("Enter a sentence: ")
vowels = "aeiouAEIOU"
modified_sentence = ""
for char in sentence:
    if char in vowels:
        modified_sentence += "*"
    else:
        modified_sentence += char
print("Modified sentence:", modified_sentence)






