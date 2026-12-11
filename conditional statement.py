program 19
Online Shopping Discount System
Max Score: 5 | Difficulty: easy
Problem Statement:
An online shopping application provides discounts to customers based on their total purchase amount. Write a Python program to calculate the discount amount and the final bill based on the following conditions:
If the purchase amount is above ₹10,000, a 20% discount is provided.
If the purchase amount is between ₹5,000 and ₹10,000 (inclusive), a 10% discount is provided.
If the purchase amount is between ₹2,000 and ₹4,999, a 5% discount is provided.
If the purchase amount is below ₹2,000, no discount is provided.
Calculate and display the discount amount and final bill.
  amount=float(input(""))
if (amount>10000):
    discount=amount*0.20
    
elif(5000<=amount<=10000):
    discount=amount*0.10
elif(2000<=amount<=5000):
    discount=amount*0.05
else:
    discount=0
    final_amount=amount-discount
print(f"Discount Amount: {discount:.2f}")
print(f"Final Bill: {final_amount:.2f}")
Input:
12000
Output:
Discount Amount: 2400.00
Final Bill: 9600.00

program 20
Student Grade Calculation
Max Score: 5 | Difficulty: easy

Problem Statement:

A college evaluates students based on their marks in five subjects. Write a Python program to calculate the total marks, average marks, and grade of a student based on the given grading system.

Grading System:
Average Marks Grade
90–100 A
80–89 B
70–79 C
60–69 D
50–59 E
Below 50 Fail
m1=int(input())
m2=int(input())
m3=int(input())
m4=int(input())
m5=int(input())

total=m1+m2+m3+m4+m5
print(f"Total Marks: {total}")
avg=total/5
print(f"Average Marks: {avg:.2f}")
if (90<=avg<=100):
    print("Grade: A")
elif (80<=avg<=89):
    print("Grade: B")
elif(70<=avg<=79):
    print("Grade: C")
elif(60<=avg<=69):
    print("Grade: D")
elif(50<=avg<=59):
    print("Grade: E")
else: 
    print("Grade: Fail")
  Input:
95
92
88
90
85

Output:
Total Marks: 450
Average Marks: 90.00
Grade: A

program 21
ATM Withdrawal System
Max Score: 5 | Difficulty: easy

Problem Statement:

An ATM allows customers to withdraw money based on certain conditions. Write a Python program to validate the withdrawal request and display the remaining account balance or an appropriate error message.
total_amt=int(input())
withdrawl_amt=int(input())

if withdrawl_amt>0:
    if withdrawl_amt % 100==0:
      if total_amt>withdrawl_amt:
      
        remaining_bal= total_amt-withdrawl_amt
       
        if remaining_bal>=1000:
          Balance=total_amt-withdrawl_amt
          print(f"Remaining Balance: {Balance}")
        else:
          print(f"Minimum balance of Rs. 1000 must be maintained")
      else:
        print(f"Insufficient balance")
    else:
      print(f"Withdrawal amount must be a multiple of 100") 
else:
    print(f"Invalid withdrawal amount")
  Input
5000
2000

Output
Remaining Balance: 3000

program 22
Electricity Bill Calculation
Max Score: 5 | Difficulty: easy

Problem Statement
An electricity board calculates the electricity bill based on the number of units consumed by a customer.
units=int(input())
if units <= 100:
  total_bill=units*2
elif(101 <=units<= 200):
  total_bill=(100*2)+(units-100)*3
elif(201<= units<= 300):
  total_bill=(100*2)+(100*3)+(units-200)*5
else:
  total_bill=(100*2)+(100*3)+(100*5)+(units-300)*7
print(f"Electricity Bill: Rs. {total_bill}")
Input
250

Output
Electricity Bill: Rs. 750

program 23
Employee Bonus Calculation
Max Score: 5 | Difficulty: easy

Problem Statement
A company provides bonuses to employees based on their years of experience.
salary=int(input())
experience=int(input())
if (experience>10):
  bonus=salary*0.2
elif(experience>=6 and experience<=10):
  bonus=salary*0.15
elif(experience>=3 and experience<=5):
  bonus=salary*0.10
else :
  bonus=salary*0.05
print(f"Bonus: Rs. {bonus:.1f}")
print(f"Final Salary: Rs. {salary+bonus:.1f}")
Input
30000
12

Output
Bonus: Rs. 6000.0
Final Salary: Rs. 36000.0

program 24
Movie Ticket Booking
Max Score: 5 | Difficulty: easy

Problem Statement
A cinema provides ticket discounts based on the customer's age.

The discount percentages are given below:

Below 12 years: 50% discount.
12–25 years: 20% discount.
26–59 years: No discount.
60 years and above: 30% discount.
Write a Python program to calculate the discount amount and final ticket price based on the customer's age and ticket cost.
cus_age=int(input())
tic_price=int(input())
if cus_age<12:
  dic_price=tic_price*0.5
elif (12<=cus_age<=25):
  dic_price=tic_price*0.2
elif(26<=cus_age<=59):
  dic_price= 0
else:
  dic_price=tic_price*0.3
print(f"Discount: Rs. {dic_price:.1f}")
final_price=tic_price-dic_price
print(f"Final Ticket Price: Rs. {final_price:.1f}")
Input
30
600

Output
Discount: Rs. 0.0
Final Ticket Price: Rs. 600.0

program 25
Leap Year Identification
Max Score: 5 | Difficulty: easy

Problem Statement
A calendar application needs to identify whether a given year is a leap year.
year=int(input())
if year>0:
  if (year%400==0)or(year%4==0)and(year%100!=0):
    print("Leap Year")
  else:
    print("Not a Leap Year")
Input
2024
Output
Leap Year

program 26
Employee Attendance Eligibility
Max Score: 5 | Difficulty: easy

Problem Statement
A company determines an employee's attendance status based on the percentage of attendance.
working_days = int(input())
present_days = int(input())
percentage = (present_days / working_days) * 100
print(f"Attendance Percentage: {percentage:.2f}%")
if percentage >= 95:
    print("Excellent Attendance")
elif percentage >= 85:
    print("Good Attendance")
elif percentage >= 75:
    print("Eligible for Examination")
else:
    print("Not Eligible")
Input
100
96
Output
Attendance Percentage: 96.00%
Excellent Attendance

program 27
Bank Interest Calculation
Max Score: 5 | Difficulty: easy

Problem Statement
A bank provides different annual interest rates based on the deposit amount.
deposit_amount = float(input())
if deposit_amount > 500000:
    rate = 8
elif deposit_amount >= 200000:
    rate = 6
elif deposit_amount >= 50000:
    rate = 4
else:
    rate = 2
annual_interest = (deposit_amount * rate) / 100
maturity_amount = deposit_amount + annual_interest
print(f"Annual Interest: Rs. {annual_interest:.2f}")
print(f"Maturity Amount: Rs. {maturity_amount:.2f}")
Input
600000
Output
Annual Interest: Rs. 48000.00
Maturity Amount: Rs. 648000.00

program 28
Number Classification
Max Score: 5 | Difficulty: easy

Problem Statement:

A mathematical application receives an integer from the user. Write a Python program to classify the given number based on the following conditions:
n = int(input())
if n==0:
    print("Zero")
    print("Even")
elif n > 0:
    print("Positive")
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
else:
    print("Negative")
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
Input:
25

Output:
Positive
Odd


program 29
Water Tank Monitoring
Max Score: 5 | Difficulty: easy

Problem Statement:

A smart water tank monitoring system displays the tank status based on the percentage of water available. Write a Python program to identify and display the current water level status according to the following conditions:

0% – Empty Tank
1%–25% – Low Water
26%–75% – Medium Water
76%–99% – High Water
100% – Tank Full
n = int(input())
if n==0:
    print("Empty Tank")
elif n<=25:
    print("Low Water")
elif n<=75:
    print("Medium Water")
elif n <= 99:
    print("High Water")
else:
    print("Tank Full")
Input:
0
Output:
Empty Tank

program 30
Mobile Recharge Plan Selection
Max Score: 5 | Difficulty: easy

Problem Statement:

A telecom company offers three mobile recharge plans with different prices, daily data limits, and validity periods. Write a Python program that accepts the plan number from the user and displays the corresponding plan details.

Recharge Plan Details:
Plan Number Price Daily Data Validity
1 Rs. 199 1 GB/day 28 days
2 Rs. 299 2 GB/day 28 days
3 Rs. 499 3 GB/day 56 days
  n=int(input())
if n==1:
    print("Plan Price: Rs. 199")
    print("Daily Data: 1 GB/day")
    print("Validity: 28 days")
elif n==2:
    print("Plan Price: Rs. 299")
    print("Daily Data: 2 GB/day")
    print("Validity: 28 days")
elif n==3:
    print("Plan Price: Rs. 499")
    print("Daily Data: 3 GB/day")
    print("Validity: 56 days")
else:
    print("Invalid Plan")
Input:
1

Output:
Plan Price: Rs. 199
Daily Data: 1 GB/day
Validity: 28 days


