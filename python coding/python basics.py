# # # s=input().split()
# # # print(s)
# # s=input().split(_)
# # print(s)
# s=input()
# l=len(s)
# print(l)

# x=input().split()
# y=list(map(int,x))
# print(x)
# print(y)

# x=input().split()
# y=list(map(str,x))
# print(x)
# print(y)

# '''list methods'''

# l=[]
# l.append(10)
# l.append(20)
# print(l)
# l.extend([30,40])
# print(l)


'''String indexing'''
# s="world!"
# print(s[4])

'''string slicing'''
# s=input()
# # print(s[0:7])
# # print(s[:7])
# # print(s[::4])
# print(s[::-1])
# r=s[::-1]
# if s==r:
#     print("palindrome")
# else:
#     print("not palindrome")

'''for loop'''
# # for i in range(0,10):
# #     print(i)

# for i in range(1,20,4):
#     print(i)

'''for each loop'''

# s=input()
# for i in s:
#     print(i)
#     print(i,end=" ")

# s=input()
# ch=""
# n=""
# for i in s:
#     if i.isalpha():
#         ch+=i
#     elif i.isdigit():
#         n+=i
# print(ch)
# print(n)

# s=int(input("enter"))
l=list(map(int,input().split()))
target=int(input("enter target"))
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==target: 
            print([i,j])
            break
