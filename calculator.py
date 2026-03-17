#calculator has addition operation which accepts two numbers from console and display addition on screen
 # Input
name1 = input("Enter name 1: ")
roll1 = eval(input("Enter roll number 1: "))
marks1 = eval(input("Enter marks 1: "))

name2 = input("Enter name 2: ")
roll2 = eval(input("Enter roll number 2: "))
marks2 = eval(input("Enter marks 2: "))

name3 = input("Enter name 3: ")
roll3 = eval(input("Enter roll number 3: "))
marks3 = eval(input("Enter marks 3: "))

# Finding sorted order of marks
low = min(marks1, marks2, marks3)
high = max(marks1, marks2, marks3)
mid = marks1 + marks2 + marks3 - low - high

# Printing table
print("{:<15}{:<15}{:<10}".format("Name", "Roll No", "Marks"))
print("-" * 40)

print("{:<15}{:<15}{:<10}".format(
    name1 * (marks1 == low) + name2 * (marks2 == low) + name3 * (marks3 == low),
    roll1 * (marks1 == low) + roll2 * (marks2 == low) + roll3 * (marks3 == low),
    low
))

print("{:<15}{:<15}{:<10}".format(
    name1 * (marks1 == mid) + name2 * (marks2 == mid) + name3 * (marks3 == mid),
    roll1 * (marks1 == mid) + roll2 * (marks2 == mid) + roll3 * (marks3 == mid),
    mid
))

print("{:<15}{:<15}{:<10}".format(
    name1 * (marks1 == high) + name2 * (marks2 == high) + name3 * (marks3 == high),
    roll1 * (marks1 == high) + roll2 * (marks2 == high) + roll3 * (marks3 == high),
    high
))
