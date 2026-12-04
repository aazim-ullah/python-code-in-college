"""1. wap to print a score b """# aazim score 98
# name = "ravi"
# score = 90
# print(f"{name} scored {score}")
# a=10
# b=20
# print(f"{a} + {b} = {a+b}")


"""2. wapp that ask user to enter their name, remove any extra space and convert the name to lowercase if the entered name 
 is in qoutes "abhijit" display "Welcome Abhijit" otherwise display invalid user"""#welcome abhijit or invalid user
# name = input("Enter your name: ")
# name = name.strip().lower().replace(" ","")
# if name== "abhijit":
#     print("Welcome ",name[0].upper()+name[1:])
# else:
#     print("Invalid user")


"""3. join function"""#python is easy
# word = ["Python","is","Esay"]
# print(" ".join(word))


"""4. join map"""#join them ans is 10 20 30
# num=[10,20,30]
# print(" ".join(map(str,num)))


"""5. round function"""#round off to x decimal places
#price = 23.5435643
#print(round(price,2))
#print(f"price:{price:.2f}")


"""6. decimals points"""# decimal points
# marks = 97.346
# print(f"MARKS:{marks:.1f}")
# print(f"MARKS:{marks:.2f}")
# print(f"MARKS:{marks:.3f}")


"""7. strip function"""#.strip
#print(f"{'Abhijit':4}")

# name = input("Enter your name: ").strip()
# Sub = input("Enter subject: ").strip()
# mark = float(input("Enter your marks: "))
# print("="*35)
# print("          Student Report")
# print("="*35)
# print(f"Student Name:{name}")
# print(f"Subject     :{Sub}")
# print(f"Marks       :{mark:.2f}")
# print("="*35)


"""8. create list of fruits and print 3rd element and 5th elements"""#slicing and indexing
#fruits=[5,6,7,87,989,89,7,82]
#print(fruits[2:5:2])
#print(fruits[3:-2:2])


"""9. create a list now take input for user and check condition user found or not found """#user found or not
# students= ["Aazim","Aman","Lokesh","Happy","Lashker"]
# name= input("Enter student name:")
# if name in students :
#     print(name,"is a mard")
# else:
#     print("Student not found")


"""10. Grade and pass eligiblity"""#passed or ghee khatam
# marks = int(input("Enter your marks: "))
# if marks >= 33:
#     print("You have passed")
# else:
#     print("Ghee Khatam 🥀🥀 ")


"""11. create a code to safely division"""#division in fraction form
# numerator = int(input("Enter numerator: "))
# denominator = int(input("Enter denominator: "))
# if denominator != 0:
#     print(f"{numerator}/{denominator}",numerator/denominator)
# else:
#     print("Cannot divide by 0")


"""12. slicing """#print every letter on next line out of range at last
# a="aazim"
# for i in range(9):
#     print(a[i])


"""13. finding even odd"""#odd or even
# a=int(input("Enter a number: "))
# if a%2==0:
#     print("Even number")
# else:
#     print("Odd number")         


"""14. pop fun"""#remove and gives back last item
# l1=[50,34,49,23]
# a=mark.pop(2)
# print(a)
# print(mark) 


"""15. append func"""#add x at last
# l2=[]
# for x in l1:
#     l2.append(x*2)
# print(l2)


"""16. multiplication table"""#table between a speific range
# a=int(input("Enter a no for table"))
# b=int(input("enter a no"))
# for k in range(a,b+1):
#     for i in range(1,11):
#         print(k,"x",i,"=",k*i)


"""17. multiplication table by user def fun"""# user def fun
# def multi_table(a):
#     for i in range(1,11):
#         print(a,"x",i,"=",a*i)

# multi_table(5)


"""18. uppercase"""#i.upper()
#name = ["Aazim","Soham","Abhijit","Lashker"]
# name_up = []
# for i in name:
#     result = i.upper()
#     name_up.append(result)

#name_up= [i.upper() for i in name]

# print(name)
# print(name_up)


"""19. lowercase"""#i,lower()
#name=["RAMESH", "RUPESH", "MAHESH", "RAKESH","SURESH"]
#result=[i.lower() for i in name]
#print(result)


"""20. score greater or equal"""#x is greater than 70
# score=[56,78,98,95,45,88,90,67,73,92,43]
# result= [x for x in score if x>=70]
# print(result)


"""21. use of =="""#Aazim==Aazim
# name = input("Enter your name:")
# print("Aazim"==name)


"""22. print greater less than"""
# temp = 72
# print(temp>100)
# print(temp<100)
# print(temp>=72)
# print(temp<=72)


"""23. true false """#gies true coz 87 lies between them
# score = 87
# print(0<= score <= 100)
# marks= 89
# print(80<marks <97)


"""24. bigger than lr in between"""# gives bigger or in range
# a=10
# if a > 5:
#     print("Bigger than 5")
#     if a <= 15:
#         print("Betewwn 5 and 15")


"""25. Wap that accept marks and prints result"""#print pass failed or merit
# marks=int(input("Enter your marks"))
# if 100 >= marks >= 75:
#     print("Merit")
# elif 40 <= marks <= 74:
#     print("Pass")
# elif 0 <= marks < 40:
#     print("Fail")
# else:
#     print("Invalid marks")


"""26. range function use"""#print aazim 
# for i in range(5):
#     print("Aazim")


"""27. welcome to quad with name"""#hii aazi welcome to quad
# student = ["Aazim","Matrik","Pratyush","Shubham","Adhyayan"]
# for i in student:
#     print(f"Hi {i}, Welcome to Quad!")


"""28. print i"""# print python letter in next line
# word = "PYTHON"
# for i in word:
#     print(i)


"""29. write i and print total"""#print i and then give all no sum
# total = 0
# for i in range(1,10):
#     print(i)
#     total += i
# print("Total is", total)


"""30. second meth of 29"""# same in diff way
# total = 0
# add = 1
# while add <=5:
#     total = total + add
#     print(add)
#     add += 1
# print("Total is",total)


"""31. range and while"""
# i=1
# for i in range(0,5):
    
#     while i<5:
#         i=i+1
# print(i)


"""32. print aarzu len no of times"""
# n = "aarzu"
# for i in range(0,len(n)):
#     print(n)


"""33. use of pass"""
# for i in range(1,6):
#     if i ==3 :
#         pass
#     print(i)


"""34. use of continue """
# for i in range(1,101):
#     if i % 7 == 0:
#         continue
#     print(i)

"""35. Find the sum of all number form 1-100 that are divisible by 3 but not by 5"""#and condition both true
# result = 0
# for i in range(1,101):
#     if i % 3==0 and i % 5 != 0:
#         result += i
# print(result)


"""36. write even no till 10 include 0"""#use of while loop
# x = 0
# while x <= 10:
#     print(x)
#     x = x + 2


"""37. 5 to 1 and end"""#print 5 4 3 2 1 end
# n = 5
# while n > 0:
#     print(n)
#     n = n - 1
# print("End")


"""38 .continious addition of no""" #1 3 6 10 15
# a = 0
# b = 1
# while b <= 5:
#     a = a + b
#     b = b + 1
#     print(a)


"""39. factorial value"""#gives factorial values
# a = 1
# b = 1
# while b <= 5:
#     a = a * b
#     b = b + 1
#     print(a)


"""40. print python is awesome using pop """#python is awesome
# a = ["Python","is","Awesome"]
# b = 0
# result = ""
# while b < len(a):
#     result = result + " " + a[b] #print(a[b],end="")
#     b += 1
# print(result)


"""41. enter anything quit"""#if use quit it end loops
# entry = ""
# while entry != "quit":
#     entry = input("Enter a word (or quit): ")
#     if entry != "quit":
#         print("You entered: ", entry)


"""42. number pattern"""#recipocal equilateral triangle numble pattern
# for i in range(5,0,-1):
#     print(" "*(5-i),end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()


"""43. explaining iteration and iteration condition"""# basics
# i=0 #iterator
# while i<5: #iteration condition
#     print(i) 
#     i=i+1


"""44. reverse value of i"""#5 to 0
# i=5
# while i>=0:
#     print(i)
#     i=i-1


""""45. print quad ai and check len"""#quad ai 8008
# i=1
# while i<=1000:
#     print("quadai\n "*i)
#     i=i+1
# print(len("quadai\n "*i))


"""46. indefinite loop"""#infinite
# i=1
# while i%1==0:
#     print(i)
#     i=i+1   


"""47. searching and finding index """#searching and foumd

# name =["abhijit","aazim","soham","pratyush","shubham","adityan","ashish","abhishek","aditya","ashutosh","amit","anurag","arjun","ankit","arvind","anmol","aman","anand","anil","arvind","ashok","atul","ajay","akshay","alok","abhay","anupam","ashish","arvind","amitabh"]
# x = "amitabh"
# ind = 0
# while ind < len(name):
#     if name[ind] == x:
#         print("found at index", ind)
#     else :
#         print(f"searching {name[ind]} at index {ind}")

#     ind+=1


"""48. star pattern high on left"""#recipocal right triangle
# n = int(input("enter the range of star"))
# for i in range(n):
#     for j in range(n-i):
#         print("*", end = " ")
#     print()


"""49. star pattern inc high on right"""# right angle triangle 
# n=6
# for i in range(n):
#     for j in range(i+1):
#         print(" ", end = " ")
#     for j in range(i,n):
#         print("*", end = " ")
#     print() 


"""50. combine above both"""#right angle triangle and recipocal
# n=6
# for i in range(n):
#     for j in range(i):
#         print("*", end = " ")

#     for j in range(i,n):
#         print(" ", end = " ")

#     for j in range(i,n):
#         print("x", end = "")
#     print() 


"""51. def funt for multiplication"""# user def funct and use print instead of check to get something
# def multi(a,b):
#     return a*b
# sum=multi(4,99)
# print(sum)

#if use return 396 if print 396 none coz 396 uses in first print secont print is empty


"""52. position vs keyword arguments"""
# def intro(name,age):
#     print(f"{name} is {age} years old")

# intro("ravi",18) #ravi is 18 years old
# intro(18,"ravi") #18 is ravi years old
# intro("ravi") #typeerror and 1 positional argument missing


"""53. arg function"""
# def func_name(*args):#in place of a,b,c,d,e
#     for item in args:
#         print(item)

# name=("jubair","lashkar","aur","vasim","alam")
# func_name(*name)


"""54. WAP to write ur name and age using arg function"""
# def display_info(*args):
#     print(f"My name is {args[0]} age {args[1]}")

# # Calling the function with name and age
# display_info("Alexa", 20)


"""55. normal arg and kwargs"""
# def func(norml,*args,**kwiwi):
#     print(normal)
#     for item in args:
#         print(item)
#     print("\nnow i would introduce bokachoda log")



"""56. waf that accept and print each argument using for loop"""
# def deepke(*args):
#     for i in range(len(args)):
#         print(args[i])
# deepke("jeet","jeet","abhijeet","ooh")



"""57. len *arg function"""
# def total(*arg)
#     for  in range(len(*arg)):
#         print()



"""58. USING DEF FUNCTION FIND SQUARE OF 6"""
# def square(n):
#         return n*n
# print(square(6))

# """using lamda"""
# sq = lambda n:n*n
# print(sq(6))



"""59. Using lamda function"""
# num=6
# print((lambda n:n*n)(num))

# add=lambda a,b:a+b
# print(add(30,45))

# check = lambda n:"even" if n%2==0 else "odd"
# print(check(100))



"""60. Using lamda find greater number"""
# a=50
# b=30
# gtr= (lambda a,b: "a>b" if a>b else "a<b")
# print(gtr(a,b))



"""61. Using lambda do sorting"""
# a=[50,60,30,45,27,3]
# c= lambda a:sorted(a)
# print(c(a))



"""62. recurssion"""
# def factorial(n):
#     if n <= 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(4))  

"""Or"""
# def factorial(n: int):
#     if n==0 or n==1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(4))



# """63. sum of digits"""
# def sum(n):
#     if n==0:
#         return 0
#     return (n%10)+sum(n//10)
# print(sum("06883"))



"""63. sum of digits"""
def digit_sum(n):
    n = int(n)
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)

print(digit_sum("06883")) 



"""64. reverse a no with recursion sum of natural no"""