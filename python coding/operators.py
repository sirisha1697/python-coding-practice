""" 
Operators 
A Operator is a special symbol which is used to perform an operation on 
operands 
c = a+b "+" 
c , a, b is operands 
1. Arthimetic Operator 
2. Relational/Comparsion Operator 
3.Assignment Operator 
4.Logical Operator 
5.Bitwise Operator 
6.Identity Operator 
7.Memebership Operator 
""" 
#Arthimetic Operator : An Arthimetic Operators is used to perform 
Arthimetic/Mathematical Operations 
""" 
They are + - * / // % ** 
""" 
a=int(input("enter a number: ")) 
b = int(input("enter a number: ")) 
print("The addition of",a+b) 
print("The subtraction of ",a-b) 
print("The multiplication of",a*b) 
print("The division of",a/b)# 
print("The floor division of",a//b)#Which returns the integral part of 
quotient 
print("The modular division of",a%b)#Which returns the remainder 
print("The power of",a**b) 
""" 
Logical Operators are used to perform logical Operations 
The Operators are 
Logical OR--If one of the condition is True then its going to Return the 
True 
Logical AND-- If Both the conditions are True then its going to return the 
True 
Logical NOT-- It just negotiates the condition 
""" 
a = 23 
b = 30 
c = a<b and b>a #t and t -- t 
print(c)#True 
d = 40 
e = 45 
f = d>e or e>d # f or t --t 
print(f)#true 
a = 1 
print(not(a)) #FALSE 
a = 0 
print(not(a)) #True 
""" 
Realtional Operator/Comparsion Operator 
The Operators are used to compare the Values  and return the Boolean 
values 
The operators are >, <, >=,<=, ==,!= 
""" 
a = int(input("enter a number: ")) 
b = int(input("enter a number: ")) 
print("The greater value", a>b) 
print("The lesser value", a<b) 
print("The greater than and equals too value",a>=b) 
print("The lesse than and equals too value",a<=b) 
print("the equals too value",a==b) 
print("the not equals too value",a!=b) 
""" 
Membership operators are used to check the values are present 
in a given sequence or not 
the operators are in not in 
""" 
x = ["apple", "banana", "jack", "kiwi"] 
print("pineapple" in x) #False 
print("apple" in x)#True 
print("dragon" not in x)#True 
print("banana" not in x)#False 
"""" 
identity operators are used to compare the values and return boolean 
values 
the operators are is / is not 
""" 
x = [ 1,2,3] 
y = [4,5,6] 
z =x 
print(x is z)#True 
print(x is y)#False 
print(x is not y)#True 
print(z is not y)#True 
""" 
Logical Operators are used to perform logical Operations 
The Operators are 
Logical OR--If one of the condition is True then its going to Return the 
True 
Logical AND-- If Both the conditions are True then its going to return the 
True 
Logical NOT-- It just negotiates the condition 
""" 
a = 23 
b = 30 
c = a<b and b>a #t and t -- t 
print(c)#True 
d = 40 
e = 45 
f = d>e or e>d # f or t --t 
print(f)#true 
a = 1 
print(not(a)) #FALSE 
a = 0 
print(not(a)) #True 
