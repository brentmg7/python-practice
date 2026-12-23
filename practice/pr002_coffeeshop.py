#Running a basic Coffee Shop

name = input("What is your name?\n")

print("Hello " + name + ", thank you so much for coming in today!\n\n\n") 

menu = "Black Coffee, Americano, Espresso, Cappucino, and Latte"

print(name + ", What would you like from our menu today? Here's what we're serving.\n" + menu)

order = input()

price = 8

qty = input(" How many " + order + " would you like?\n")

total = price * int(qty)

print("Thank you, your total is $" + str(total))

print("Sounds good, " + name + ", we'll have your " + qty +" "+ order+ " ready for you in a moment.")
