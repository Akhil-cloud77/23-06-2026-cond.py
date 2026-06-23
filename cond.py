#if else 
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

#if elif else
def grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

print(grade(85))

# odd or even
import random

num = random.randint(1, 100)

print(num)

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
