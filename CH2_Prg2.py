#Benjamin Gonzales
#CH2 Practice Prg2
#Calculate miles per gallon

start = float(input("Enter the beginning odometer reading: "))
end = float(input("Enter the ending odometer reading: "))
gallon = float(input("Enter the number of gallons of gas used: "))

miles = end - start
mpg = miles / gallon

print()
print("U Auto Know")
print("MPG for the last", format(miles, ".2f"), "is", format(mpg, ".2f"))