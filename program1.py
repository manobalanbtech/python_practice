Python Practice

Program 1: Shopping Bill Calculator

Python Code

price1 = float(input("Enter first product price: "))
price2 = float(input("Enter second product price: "))

total = price1 + price2
higher = max(price1, price2)
lower = min(price1, price2)

print("Total Bill:", total)
print("Higher Price:", higher)
print("Lower Price:", lower)

Output

Enter first product price: 100
Enter second product price: 50
Total Bill: 150.0
Higher Price: 100.0
Lower Price: 50.0
