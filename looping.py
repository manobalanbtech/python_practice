program 31
Count the Number of Digits
Max Score: 5 | Difficulty: easy

Problem Statement:

Write a Python program to count the total number of digits in a given integer without converting the number into a string. The program should handle both positive and negative integers.
num=abs(int(input()))
count=0
if num==0 :
  print("1")
else:
  while num>0:
    num=num//10
    count+=1
  print(count)
Input :
90876 
Output :
5

program 32
Sum of Even and Odd Digits
Max Score: 5 | Difficulty: easy

Problem Statement:

Given an integer N, write a Python program to calculate the sum of all even digits and the sum of all odd digits separately. Print both sums.
num=abs(int(input()))
even_num=odd_num=0
while num>0 :
  digit=num%10
  if(digit%2 == 0):
    even_num+=digit
  else:
    odd_num+=digit
  num=num//10
print(f"Sum of even digits={even_num}")
print(f"Sum of odd digits={odd_num}")
Input:
583246
Output:
Sum of even digits=20
Sum of odd digits=8

program 33
Find the Smallest Digit
Max Score: 5 | Difficulty: easy

Problem Statement:

Given an integer N, write a Python program to find the smallest digit present in the given number.
num=abs(int(input()))
if num==0 :
  print("0")
else:
  
    min_val=10
    while num>0 :
      digit=num%10
      if digit<min_val:
        min_val=digit
      num=num//10
    print(min_val)
Input:
583925
Output:
2

program 34
Find the Second Largest Digit
Max Score: 5 | Difficulty: easy

Problem Statement:

Given an integer N, write a Python program to find the second-largest distinct digit in the given number. If the number contains fewer than two distinct digits, print -1.
num=abs(int(input()))
max_val=smax=-1
if num==0 :
  print("-1")
else:
  while num>0 :
    digit=num%10
    if digit>max_val :
      smax=max_val
      max_val=digit
      
    elif digit<max_val and digit>smax :
      smax=digit
    num=num//10
  print(smax)
Input:
583925

Output:
8

program 35
Reverse Number
Max Score: 5 | Difficulty: easy

Problem Statement:

Given an integer N, write a Python program to reverse its digits using a loop. The program should handle both positive and negative integers.
num=int(input())
sign=1
if num<0:
  sign=-1
  num=abs(num)
rev=0
while num>0:
  digit=num%10
  rev=rev*10+digit
  num=num//10
print(rev*sign)
Input: 12345
Output: 54321

program 36
Palindrome Integer
Max Score: 5 | Difficulty: easy
Problem Statement:
Given an integer n, determine whether its decimal representation reads the same from left to right and right to left. Negative integers are not considered palindromes. The integer 0 is a palindrome.
num=int(input())
temp = num
rev=0
while num>0 :
  digit=num%10
  rev=rev*10+digit
  num=num//10
print("YES" if temp==rev else "NO")
Input: 1221
Output: YES

program 37
Armstrong Number
Max Score: 5 | Difficulty: easy

Given a non-negative integer, determine whether it is an Armstrong number. An Armstrong number is equal to the sum of its digits, each raised to the power of the number of digits.
num=int(input())
temp=num
count=0
while num>0 :
  num=num//10
  count+=1
num=temp
argnum=0
while num>0 :
  digit=num%10
  argnum=argnum+digit**count
  num=num//10
if(temp==argnum):
  print("Armstrong Number")
else:
  print("Not Armstrong Number")
Input: 123
Output: Not Armstrong Number

program 38
Factor Count
Max Score: 2

Given a positive integer N, find how many positive factors (divisors) it has. A factor is a positive integer that divides N exactly, with no remainder. Count N itself and 1 as factors.
num=int(input())
count=0
for i in range(1,num+1):
  if num%i==0:
    count+=1 
print(count)
Input
36
Output
9

program 39
Prime Check
Max Score: 5 | Difficulty: easy

Given an integer n, determine whether it is a prime number. A prime number is an integer greater than 1 that has exactly two positive divisors: 1 and itself. Check divisibility using a loop.

Print Prime Number if n is prime; otherwise, print Not Prime Number.
num=int(input())
if num<=1 :
  print("Not Prime Number")
else:
  for i in range(2,(num//2)+1):
    if num%i==0 :
      print("Not Prime Number")
      break
  else:
    print("Prime Number")
Input:
29
Output:
Prime Number


program 40
Find the GCD
Max Score: 5 | Difficulty: easy

Given two positive integers, find and print their Greatest Common Divisor (GCD). The GCD is the largest positive integer that divides both numbers without leaving a remainder.
num1,num2=map(int,input().split())
gcd=0
for i in range(1,min(num1,num2)+1):
  if num1%i==0 and num2%i==0 :
    gcd=i
print(gcd)
Input:
24 36
Output:
12

program 41
Digit Factorials
Max Score: 2

Given a non-negative integer, calculate the sum of the factorials of its digits. The factorial of a digit d is the product of all positive integers from 1 to d; by definition, 0! = 1.
num=int(input())
if num==00:
  print(1)
else:
  sum_num=00
  while num>0 :
    digit=num%10
    fact=1
    for i in  range(1,digit+1):
      fact=fact*i
    sum_num=sum_num+fact
    num=num//10
  print(sum_num)
Input:
10
Output:
2
