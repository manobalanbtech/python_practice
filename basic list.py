program  6
Given a list of integers and a zero-based index, print the element at that index.
size=int(input())
s=[]
for i in range(0,size) :
  s.append(int(input()))
index=int(input())
print(s[index])
Input:

5
10
20
30 
40
50
2
Output:

30
program 7
Given a list of integers, perform these operations in order:

Add the given value to the end of the list.
Insert another value at the specified position. Positions are zero-based, so position 0 is the beginning of the list.
Remove the first occurrence of the given value.
Print the list after all three operations, with its values separated by spaces.
size=int(input())
li=list(map(int,input().split()))
a=li.append(int(input()))
b,index=map(int,input().split())
li.insert(index,b)
c=li.remove(int(input()))
for i in li :
  print(i,end=" ")
Input:

3
1 2 3
4
9 1
2
Output:

1 9 3 4
prograam 8
Given an array, perform exactly one operation: delete an element at a specified index, or update the element at that index with a new value. Indices are zero-based, so the first element is at index 0.
  size=int(input())
li=list(map(int,input().split()))
oplist=list(input().split())
if oplist[0]=='D':
  index=int(oplist[1])
  li.pop(index)
elif oplist[0]=='U':
  index=int(oplist[1])
  val=int(oplist[2])
  li[index]=val
  
if len(li)==0:
    print("EMPTY")
else:
  print(*li)
Input

5
10 20 30 40 50
D 2
Output

10 20 40 50
program 9
List Arithmetic
Max Score: 2

Given five integers, calculate their sum and product using a loop. Read the numbers into a list, then visit each element to update both results.
li=list(map(int,input().split()))
s=0
p=1
for i in li :
  s=s+i
  p=p*i
print(s)
print(p)
Input

1 2 3 4 5
Output

15
120
program 10
Given a list of integers, count how many are even and how many are odd. The number 0 is considered even.
size=int(input())
count=0
c=0
li=list(map(int,input().split()))
for i in li :
  if i%2==0 :
    count+=1
  else:
    c+=1 
print(count,c,end=" ")
Input

5
1 2 3 4 6
Output

3 2
program11
Sign Counts
Max Score: 2

Given a list of integers, count how many are positive, how many are negative, and how many are zero.
size=int(input())
count=0
c=0
n=0
li=list(map(int,input().split()))
for i in li :
  if i<0 :
    count+=1 
  elif i>0 :
    c+=1 
  else:
    n+=1 
print(c,count,n,end=" ")
Input

5
1 -2 0 3 -4
Output

2 2 1
program 12
Even and Odd
Max Score: 2

Given a list of integers, separate the numbers into even and odd lists. Preserve the original order of the numbers within each list.
size=int(input())
li=list(map(int,input().split()))
even=[]
odd=[]

for i in li :
  if i % 2==0 :
    even.append(i)
  else :
    odd.append(i)
  
if len(even)==0:
  print("Even: NONE")
else :
  print("Even:",*even)

if len(odd)==0:
  print("Odd: NONE")
else :
  print("Odd:",*odd)
  Input

6
1 2 3 4 5 6
Output

Even: 2 4 6
Odd: 1 3 5

program 13
Count List Items
Max Score: 2
Given a line of space-separated integers, determine how many values it contains without using the len() function. Count the items by iterating through them. An empty line represents an empty list.
li=list(map(int,input().split()))
count=0
for i in li:
  count+=1 
print(count)
Input: 4 8 15 16 23 42 
Output: 6

program 14
List Extremes
Given a list of integers, find its largest and smallest elements without using max() or min(). Scan the list to determine both values.
size=int(input())
li=list(map(int,input().split()))
li=sorted(li)
print(li[len(li)-1],li[0])
Input:

5
3 8 -2 4 1 
Output:

8 -2

program 15
Second Largest
Given a list of integers, find its second-largest distinct value without using any sorting function. If the list contains fewer than two distinct values, output NONE.
n = int(input())
arr = list(map(int, input().split()))
sec_value = set(arr)
if len(sec_value) < 2:
    print("NONE")
else:
    sec_value.remove(max(sec_value))
    print(max(sec_value))
Input:

6
4 9 2 9 7 7
Output:

7

program 16
Manual Reversal
Max Score: 2

Given a list of integers, print its elements in reverse order. Do not use a built-in reverse() method or slicing to reverse the list; rearrange or access the elements manually.
size=int(input())
li=list(map(int,input().split()))
start=0
end=size-1
while (start<end) :
  li[start],li[end]=li[end],li[start]
  
  start+=1 
  end-=1 
print(*li)
Input:
5
1 2 3 4 5
Output:
5 4 3 2 1

program 16
Merge Lists
Max Score: 2

Given two lists of integers, create a new list containing all elements of the first list followed by all elements of the second list. Preserve the order of the elements. Do not use extend(); add the elements individually, for example by appending them in a loop.
s1,s2=map(int,input().split())
li1=list(map(int,input().split()))
if s2>0:
  li2=list(map(int,input().split()))
  print(*(li1+li2))
else:
  print(*li1)
  Input:

3 2
1 2 3
4 5
Output:

1 2 3 4 5

program 17
Remove Elements
Max Score: 2

Given a list of integers and a target integer, remove every occurrence of the target while keeping the remaining elements in their original order.
size=int(input())
li=list(map(int,input().split()))
element=int(input())
list2=[]
for i in li :
  if element!=i :
    list2.append(i)
print(*list2)
Input:
6
2 3 2 4 2 5
2

Output:
3 4 5

program 18
Number Split
Max Score: 2

Given a list of integers, separate the positive numbers from the negative numbers. Keep the original order within each group. Ignore zeros.
size=int(input())
li=list(map(int,input().split()))
l1=[]
l2=[]
for i in li :
  if i>0 :
    l1.append(i)
  else :
    if i!=0 :
      l2.append(i)
print(*l1)
print(*l2)
Input:
6
4 -2 0 7 -5 -1

Output:
4 7
-2 -5 -1
