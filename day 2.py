 # Data Types in Python
# Immutable Datatypes
# 1. strings
name="Rohan"
print(name)
print (type(name))

# 2. Int
num1=10
print(num1)
print (type(num1))

# 3. Float
num2=10.5
print(num2)
print(type(num2))

# 4. Boolean
bool1= True
print(bool1)
print(type(bool1))

# 5. Tuple
tup1=(1,2.2,"hi",(1.1,1.2,1.3))
print(tup1)
print(type(tup1))

# 6. Complex
com1=1+2j
print(com1)
print(type(com1))

# Mutable datatypes
# 1.list
list1=[1,2,3,3.2,"hi",[1,2,3]]
print(list1)
print(type(list1))

# 2.Dictionaries
dict1= {"name":"shubham","age":18}
print(type(dict1))

# 3. sets
set1={1,2,3}
print(set1)
print(type(set1))

# Indexing Datatypes
# string

str1= "python"
print(str1[0])
print(str1[1])
print(str1[2])
print(str1[3])
print(str1[4])
print(str1[5])

# List

list1=[2,3,4,5]
print(list1[3])


list2=["shubham",True,17,[1,2,3],10]
print(list2[3])
print(list2[3][1])

# Dictionaries
dict1={"name":"shubham",
       "age":18,
       "qualification":"BCA Pursuing",
       "Married" :False,
       "fruits":["mango","apple"],
       "Activities":{
       "location":"mankhurd",
       "hobbies":["Travel","dumb scrolloing"]
      }
}
print(dict1)

print(dict1["name"])
print(dict1["qualification"])
print(dict1["fruits"][1])
print(dict1["Activities"]["location"])
