"""
nestedif : a if within a if is called nested if ...
syntax if condition:
        #outer if statements
        if condition:
        #inner if statements
        else:
        #inner else statements
    else:
    statements
"""
a = 29
b = 46
c = 56
d = 49
if a==20 and b==46:
    print("the outer if is executed")
    if c==56:
        print("the inner if is executed")
    else:
        print("the inner else is executed")
else:
    print("the outer else is executed")

"""
Note : When the condition in outerif is failed the inner if is not executed eventhough the condition in innerif is true
"""