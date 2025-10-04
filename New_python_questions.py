#Q1.Write a program to input two numbers and print their sum, difference, product, and quotient.
'''x=int(input("Enter a Number:"))
y=int(input("Enter a Number:"))
print("The sum of these two numbers is",x+y)
print("The sum of these two numbers is",x-y)
print("The sum of these two numbers is",x*y)
print("The sum of these two numbers is",x/y)'''

#Q2.Write a program to check whether a number is even or odd.
'''x=int(input("Enter a Number:"))
if(x%2==0):
    print("This Number is even")
else:
    print("This Number is odd")'''

#Q3.Write a program to find the largest of three numbers.
'''x=int(input("Enter a Number:"))
y=int(input("Enter a Number:"))
z=int(input("Enter a Number:"))
if(x>y and x>z):
    print("The greatest number is",x)
elif(y>x and y>z):
    print("The greatest number is",y)
else:
    print("The greatest number is",z)'''

#Q4.Write a program to calculate the factorial of a number.
'''x=int(input("Enter a number:"))
fact=1
for i in range(1,x+1):
    fact=fact*i
print(fact)'''

#Q5.Write a program to reverse a string entered by the user.
'''x=input("Enter your Name:")
y=0
for i in x:
    y=x[::-1]
print(y)'''

#Q6.Write a program to check whether a number is a palindrome.
'''x=int(input("Enter a Number:"))
y=x
digit=0
reverse=0
leave=0
while(x!=0):
    digit=x%10
    reverse=reverse*10+digit
    x=x//10
if(reverse==y):
    print("It is a palindrome number.")
else:
    print("It is not a palidrome number.")'''

#Q7.Write a program to print the Fibonacci series up to n terms.
'''x=int(input("Enter a number:"))
a=0
b=1
for i in range(x):
    print(a)
    a,b=b,a+b'''

#Q8.Write a program to count the number of vowels in a string.
'''x=input("Enter your name:")
vowels=0
i=0
while(i<len(x)):
    if(x[i]=='A' or x[i]=='E' or x[i]=='O' or x[i]=='I' or x[i]=='U' or
       x[i]=='a' or x[i]=='e' or x[i]=='o' or x[i]=='i' or x[i]=='u'):
        vowels=vowels+1
    i=i+1
print("The number of vowels in this string is ",vowels)'''

#Q9.Write a program to read a list of numbers and print the largest and smallest numbers.
'''x=[]
i=1
y=0
n=int(input("Enter number of elements:"))
for i in range(n):
    y=int(input("Enter number:"))
    x.append(y)
print(x)'''

#Q10.Write a program to find the sum of digits of a number.
'''x=int(input("Enter Number:"))
sum1=0
while(x!=0):
    digit1=x%10
    x=x//10
    sum1=sum1+digit1
print("The sum of the digits of this number is ",sum1)'''

#Q11.Write a program to remove duplicates from a list.
'''x=[]
i=0
a=0
l=0
y=int(input("Enter number of elements:"))
for i in range(y):
    a=int(input("Enter number:"))
    x.append(a)
    l=list(set(x))
print(l)'''

#Q12.Write a program to merge two dictionaries.
'''dict1={"Name":"Devansh","ID":67,"Homeland":"India"}
dict2={"NickName":"Yashasvi","IDSchool":70,"Workland":"USA"}
dict1.update(dict2)
print(dict1)'''

#Q13.Write a program to sort a list of tuples.
'''tuple1=(6,2,3,4,5)
l=list(tuple1)
l.sort()
k=tuple(l)
print(k)'''

#Q14.Write a program to find the common elements in two lists.'''
'''list1=[1,2,3,4,5]
list2=[4,5,6,7,8]
common=[]
for i in list1:
    for j in list2:
        if(i==j):
            common.append(i)
print(common)'''

#Q15.print this pattern.
#*
#**
#***
#****
#*****
'''j=0
for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()'''

#Q16.Print this pattern:-
#*****
#****
#***
#**
#*
'''for i in range(5,0,-1):
    for j in range(i):
        print("*",end="")
    print()'''

#Q17.Print this pattern
#1
#12
#123
#1234
#12345
'''j=0
for i in range(1,7):
    for j in range(1,i):
        print(j,end="")
    print()'''

#Q18.Print this pattern
#1
#2 3
#4 5 6
#7 8 9 10
'''j=0
num=1
for i in range(1,5):
    for j in range(i):
        print(num,end="")
        num=num+1
    print()'''

#Q19.Print this pattern
#11111
#22222
#33333
#44444
#55555
'''for i in range(1,6):
    for j in range(5):
        print(i,end="")
    print()'''

#Q20.Print this pattern
#1
#22
#333
#4444
#55555
'''for i in range(1,6):
    for j in range(0,i):
        print(i,end="")
    print()'''

    
    


            

    
    

    

    
    
    
