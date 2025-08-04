"""
string is a collection of characters
we can enclose the string 
either single quotes('')
double quotes("")
triple quotes("""""")
"""
v = 'ists'
print(type(v))

v1 = "ists"
print(type(v1))

v2 = """"CSE"""'s'
print(type(v2))

#string indexing
h = "software  industry"
print(h[3])
print(h[9])
print(h[0:8])
print(h[0:9])

#String slicing
#start:stop:skip

h = "Godavari is in Rajahmundry"
print(h[0: 15:2])#n-1 --2-1 -1
#Godavari is in
#Gdvr i i
#String Predfined Methods
"""
variablename.methodname()
"""
#Lower/ Upper method in string
#Lower and Upper methods are used to convert the string into respective cases

d = "sirisha"
print(d.upper())
d1= "JYOTHI"
print(d1.lower())

#count-- count method is used to count the repetion of a substring in a given string
g = "I love python python"
print(g.count("python")) #2
print(g.count("I")) #1

#index and find methods
#index-- index()function is used to retrieve the indexes of a string in a given string
g1 = "we are the department of cse"
print(g1.index("we"))#0
#print(g1.index("ists"))#Throws the error as ValueError: substring not found
#find()is used to retrive the index but when the element was not present in a string it returns -1
print(g1.find("are"))
print(g1.find("ists")) 
#startswith/endswith
"""
this functions are used to return the boolean values when the string starts or ends with a given string
"""
g2 = "we are computer engineers"
print(g2.startswith("we")) # True
print(g2.startswith("i")) #False
print(g2.endswith("s"))#True

#Real time implementation of startswith/endswith

in_websites=[]
for i in("amazon.com", "myntra.in", "flipkart.in"):
    if i.endswith("in"):
        in_websites.append(i)
    print(in_websites)

#format is used to simply allocates the values in a given format

s = "hi {}".format("sai")
print(s)
#real time implementation
names = [ "jack" , "sparrow", "chirsti"]
for i in names:
    print("hi {} tinnara?".format(i))

#Title Method:
v5= "The wings of fire"
print(v5.title())
