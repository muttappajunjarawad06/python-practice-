#ALL TOPICS  HOME WORK QUESTIONS SLOVES
# 1.write a python program to perform basic arithmetic operations
a=10
b=20
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

# 2.write a python program to swap two number without using third variable
a,b=10,20
print(f"a:{a}, b:{b}")
b,a=a,b
print(f"a:{a}, b:{b}")

  #or
c=a
a=b
b=c
print("a:",a ,"b:",b)


 #3.write a python program in concatination 
name=input("enter you name")
age=int(input("enter your age"))
print("hello"+name+ "!you are "+str(age)+" years old")

# write a program consider one string 
s=input("enter your sentence:")
print(s.upper())
print(s.lower())
print(s.replace(" ","_"))
print(s.strip())


m=input("string:")
print(len(m.replace(" ","")))
  
  # let us consider the two numbers check the greter than 10 and less than 5
a=int(input("enter the value of a"))
b=int(input("enter the value of b"))

if a>10 and b>10:
    print("both numbers are greater than   10")
elif a<b or b<5:
    print("at least one number is less than 10")
elif not (a==b):
    print("both numbers are not equal")

# consider the age then the if age greter then 18 you are adulu and less than 18 you are minor
age=int(input("enter your age"))

if age>=18:
    print("you are an adult")
elif age<=18:
    print("you are a minor")

# 
s=input("enter the string")
print(s in "python")
print("a"in s)
print("python" not in s)

a=10
b=20
print(a&b)
print(a/b)
print(a^b)

l=["bru","milk","sugar","tea","coffee"]
l.append("water")
print(l)
l.insert(1, "juice")
print(l)
del l[2]
print(l)

m=[1,6,3,8,5]
m.sort(reverse=True)
print(m)

t=(1,2,3,4,5)
print(t[1:3])
 
## dictionary homework
dishes={
    "mudalagi": "egg rice",
    "shivapur": " rice",
     "gokak":"pure veg rice",
}
dishes["belagavi"]="idli" # add
del dishes["gokak"] # delete
print(dishes.keys())
print(dishes.values())





