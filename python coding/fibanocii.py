# s = input()
# v = ""
# for ch in s:
#     if ch not in v:
#         v += ch
# print(v)

'''check is they are same string or not given two strings a&b
input:a="Hello"
      b="hello"
output:False
input:a="Hello"
      b="World"
output:False
input:a="Hi"
      b="Hi"
output:True
'''
# a=input("enter a string")
# b=input("enter a string")
# if a==b:
#    print(True)
# else :
#     print(False)

'''
count consonants in a string
we have to count the no.of consonents in the given string.
consonants are the alphabets except vowels(a,e,i,o,u)
input:"Hello Rahul"
output:6
'''
# s = input()
# count = 0
# for ch in s:
#     if ch.isalpha() and ch not in "aeiouAEIOU":
#         count += 1
# print(count)
s=input()
x=s.lower()
c=0

for i in x:
    if i in "bcdfghjklmnpqrstvwxyz" :
        c+=1
print(c)
