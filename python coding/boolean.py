'''3. Boolean : In this we have two categories 
1.True  
2.False '''
a = True 
print(type(a)) 
b = False 
print(type(b)) 



'''Set: 
Set is a collection of items 
A Set can be enclosed in flower braces{} and separated by 
(,) 
Setsyntax setname = {val1,val2,..valn} '''
myset= {12,34,45,56.89, 45+67j, "cse",(12,23,45),True} 
print(myset) 
print(type(myset)) 
#Acessing the elements in a set 
#print(myset{0})

'''Dictionary : A dictionary is a collection of key value 
pairs 
It can be represented as {} 
Syntax = mydict={key1,valu1, kwy2,val2,key3,val3} 
Key is always unique 
Dictionary is mutable '''
mydictionary = {1:"cse", 2:2345,"dept":"cse"} 
print(mydictionary) 
print(type(mydictionary)) 
#dictionary is mutable 
mydictionary[1]="ml" 
print(mydictionary)