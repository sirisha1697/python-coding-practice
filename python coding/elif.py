""""
if the condition in "if" block is failed to execute then the elif block is executed
syntax: if condition:
            statements
        elif condition:
            statements
        else:
            statements
"""
name = input("enter a name: ")
userid = int(input("enter the userid.."))
password = input("enter a password... ")

if userid == 12345 and password=="ists@123":
    print("the if block is executed")

elif userid== 456789 and password=="ists@456":
    print("the elif block is executed")
else:
    print("the else block is executed")
