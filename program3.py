# Problem 3: Room Flooring Calculator

Write a Python program to get the length and width of a room as decimal values. Calculate the area and perimeter of the room and display both with two decimal places.

length = float(input("Enter room length: "))
width = float(input("Enter room width: "))

area = length * width
perimeter = 2 * (length + width)

print("Area:", format(area, ".2f"))
print("Perimeter:", format(perimeter, ".2f"))


 Output
Enter room length: 10.5
Enter room width: 5.5
Area: 57.75
Perimeter: 32.00
```
