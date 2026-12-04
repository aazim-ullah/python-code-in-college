"""1. grade and attendance """
# name = "Aazim"
# marks = 95
# attendence = 85
# if marks >= 90 :
#     print("Grade \'A\'")
# elif marks >= 60:
#     print("Pass")
# if attendence >= 75:
#     print("Attendence eligible")
# if marks >= 90 and attendence >= 75:
#     print(f"{name} qualify for the merit award")
# print("Evalution complete")


"""2. pass fail"""
# score = 45
# if score >= 60:
#     print("Result : Pass")
# else:
#     print("Result : Fail")


"""3. Positive or negetive"""
# num = int(input("Enter a number: "))
# if num > 0:
#     print("Posetive")
# elif num < 0:
#     print("Negetive")
# else:
#     print("Zero")


"""4. Even or odd"""
# number = int(input("Enter a number: "))
# if number % 2 ==0:
#     print("Even number")
# else:
#     print("Odd number")


"""5. Scholarship if mark grater than 80 and attendence grater than 75"""
# marks = int(input("Enter your marks: "))
# attendence = int(input("Enter your attendence: "))
# if marks >= 80 and attendence >= 75:
#     print("Eligible for scholarship")
# else:
#     print("Not eligible for scholarship")


"""6. admission approved or failed"""
# marks = int(input("Enter your marks: "))
# age = int(input("Enter your age: "))
# if marks >= 60:
#     if age >=18:
#         print("Admission Approved")
#     else:
#         print("Age is not eligible")
# else:
#     print("Marks not eligible")


"""7. age admission approve"""
# age = int(input("Enter your age: "))
# if age >= 18:
#     score = int(input("Enter your entrence score: "))
#     if score >= 75:
#         marks_12th = int(input("Enter your 12th marks: "))
#         income = int(input("Enter family annual income: "))
#         if marks_12th >= 60:
#             print("Admission Approved")
#             if income <= 300000 and score >= 90:
#                 print("Full scholarship eligible")
#         else:
#             print("Class 12th marks not eligible")
#     else:
#         print("Score is too low")
# else:
#     print("Age not eligible")




"""8. ATM Machine min balance to maintain 1000"""
# pin=int(input("Enter your pin: "))
# balance = 10000
# if pin == 1234:
#     amount = float(input("Enter the withdrawal amount: "))
#     if amount > 0:
#         if balance >= amount:
#             if balance-1000 >= amount:
#                 balance -= amount
#                 print("Your remaining balance: ",balance)
#             else:
#                 print("Maintain minimum banace of 1000")
#         else:
#             print("Amount is greater than balance")
#     else:
#         print("Amount is negetive, please correct it")
# else:
#     print("Incorrect pin")


"""14/10/2026"""
"""9.College admission"""
# math = int(input("Enter your maths marks: "))
# physics = int(input("Enter your physics marks: "))
# cs = int(input("Enter your computer marks: "))
# if 0 <= math <=100 and 0 <= physics <=100 and 0 <= cs <=100:
#     if math >= 35 and physics >= 35 and cs >= 35:
#         income = float(input("Enter your Family Anual Income: "))
#         avg = (math + physics + cs)/3
#         if avg >=85:
#             print("Primium Addmission")
#         elif avg >= 70:
#             print("Regular Adimission")
#         elif avg >= 50:
#             print("Conditional Adimission")
#         else:
#             print("Adimission Rejected")
#         if avg >= 90 and income <= 300000:
#             print("Congratulations!! You will gwt 100% scholarship")
#         elif avg >= 80 and income <= 500000:
#             print("Congratulations!! You will get 50% scholarship")
#         else:
#             print("No scholarship")
#     else:
#         print("Adimission Rejected")
# else:
#     print("Invalid Marks")


"""10. Positive or negetive"""
# num = int(input("Enter a number: "))
# if num > 0:
#     print("Posetive")
# elif num < 0:
#     print("Negetive")
# else:
#     print("Zero")


"""11. Largest of three number"""
# first = float(input("Enter first number: "))
# second = float(input("Enter second number: "))
# third = float(input("Enter third number: "))
# if first > second and first > third:
#     print(first,"is the largest number")
# elif second > first and second > third :
#     print(second,"is the largest number")
# elif third > first and third > second:
#     print(third,"is the largest number")
# else:
#     print("Please enter distinct numbers.")



"""12. Movie ticket price"""
# age = int(input("Enter your age: "))
# if age < 5:
#     print("Your entry is free")
# elif 5 <= age <= 17:
#     print("Ticket price is ₹100")
#     fee = 100
# elif 18 <= age <= 59:
#     fee = 200
#     print("Ticket price is ₹200")
# elif age >= 60:
#     print("Ticket price is ₹120")
# else:
#     print("Invalid age")
# if 18 <= age < 25:
#     std_id = int(input("If valid Student id , enter 1 :"))
#     if std_id == 1:
#         print("Final ticket price:", fee*0.8)


"""13. Number divisiblity checker"""
# num = int(input("Enter any number: "))
# if num == 0 :
#     print("The number is zero.")
# elif num % 3 ==0 and num % 5 == 0:
#     print("The number is divisible by 3 and 5")
# elif num % 3 ==0:
#     print("The number is divisible by 3")
# elif num % 5 == 0:
#     print("The number is divisible by 5")
# else:
#     print("The number is not divisible by 3 or 5")


"""14. Electrictiy Bill"""
# unit = float(input("Enter the units consumed: "))
# total= 50
# if unit >= 0:
#     if unit <= 100:
#         total += unit*2
#     elif unit <= 200:
#         total += 200 + (unit-100)*4
#     else:
#         total += 600 + (unit-200)*6
#     if total >= 1000:
#         total = total*0.9
# print("Total bill is: ",total)



"""15. College scholarship"""
# math = int(input("Enter your math marks: "))
# physics = int(input("Enter your physics marks: "))
# cs = int(input("Enter your ccomputer scince marks: "))
# if 0 <= math <= 100 and 0 <= physics <= 100 and 0 <= cs <= 100:
#     if math >= 35 and physics >= 35 and cs >= 35:
#         avg = (math + physics + cs)/3
#         income = float(input("Enter your family annual income: "))
#         if avg >= 90 and income <= 300000:
#             print("Congratulations! \nYou are Eiligible to take admission with 100% scholarship!")
#         elif avg >= 80 and income <= 500000:
#             print("Congratulations! \nYou are Eiligible to take admission with 50% scholarship!")
#         elif avg >= 70:
#             print("Congratulations! \nYou are Eiligible to take admission!")
#         else:
#             print("Admission rijected")
#     else:
#         print("You are not eligible to take admission. \nBetter luck next time.")
# else:
#     print("Invalid marks")


"""16. Triangle idnetifier"""
# t_side1 = float(input("Enter the first side of triangle: "))
# t_side2 = float(input("Enter the second side of triangle: "))
# t_side3 = float(input("Enter the third side of triangle: "))
# if t_side1 > 0 and t_side2 > 0 and t_side3 >0:
#     if ((t_side1 + t_side2) > t_side3) and ((t_side1 + t_side3) > t_side2) and ((t_side3 + t_side2) > t_side1):
#         if t_side1 == t_side2 == t_side3:
#             print("It is equlateral triangle.")
#         elif t_side1 == t_side2 or t_side1 == t_side3 or t_side2 == t_side3:
#             print("It is an isosceles trinage.")
#         else:
#             print("It is an scalene triangle.")
#     else:
#         print("It is not a valid triangle.")
# else:
#     print("Invalide input.")


"""17. ATM withdrawal Logic"""
# pin = int(input("Enter your pin: "))
# bal = 15000
# if pin == 4321:
#     withdrawal = float(input("Enter the withderawal amount: "))
#     if withdrawal > 0:
#         if withdrawal <= bal:
#             if withdrawal <= bal-2000:
#                 if withdrawal > 10000:
#                     approvel = int(input("Type 1 if approved by manager: "))
#                     if approvel == 1:
#                         bal -= withdrawal
#                         print("Transaction sucessful")
#                         print("Remaining balance: ",bal)
#                     else :
#                         print("Transaction cancelled:")
#                 else:
#                     bal -= withdrawal
#                     print("Transaction scuessful")
#                     print("Remaining balance: ",bal)
#             else:
#                 print("Please maintain minmum balance of 2000")
#         else:
#             print("Insuffecient funds")
#     else:
#         print("Please enter positive amount.")
# else:
#     print("Incorrent pin")

            

"""18. Employee bonus and promotion"""
# experience = float(input("Enter the years of experience: "))
# rating = float(input("Enter employee raiing: "))
# if experience > 0 and 0 <= rating <= 5:
#     if experience >= 10 and rating >= 4.5:
#         print("Employee will get 25% bonus and promotion!")
#     elif experience >= 10 and rating >= 3.5:
#         print("Employee will get 15% bonus, but no promotion!")
#     elif experience >= 5 and rating >= 4:
#         print("Employee will get 12% bonus!")
#     elif experience <= 5 and rating >= 4.5:
#         print("Employee will get 8% bonus!")
#     else:
#         print("No bonus")
# else:
#     print("Enter valid data.")


"""19. Login security and multiple condition"""
# attempt = 0
# username = "abhijit"
# password = "1234"
# otp = 4321
# while attempt < 3:
#     check_name = input("Enter username: ")
#     if username == check_name:
#         check_pass = input("Enter password: ")
#         if check_pass == password:
#             check_otp = int(input("Enter the otp: "))
#             if check_otp == otp:
#                 print("Login sucessful.")
#                 break
#             else:
#                 print("Login failed.")
#                 attempt += 1
#         else:
#             print("Login failed.")
#             attempt += 1
#     else:
#         print("Login failed.")
#         attempt += 1
# if attempt == 3:
#     print("Account is locked")


"""20. Print number divisible by 3 and 5 between 1-50"""
# for i in range(1,51):
#     if i % 3 ==0 and i % 5 ==0:
#         print(i,end=",")


"""21. Factorial"""
# num = int(input("Enter any number: "))
# factorial = 1
# if num > 0 :
#     for i in range(1,num+1):
#         factorial *= i
#     print(f"Factorial of {num} is {factorial}")
# else:
#     print("Enter positive intiger.")


"""22. Prime number checker"""
# num = int(input("Enter a number: "))
# check = 0
# if num > 1:
#     for i in range(2,num):
#         if num % i == 0:
#             check += 1
#     if check == 0:
#         print(num,"is a prime number")
#     else:
#         print(num,"is not a prime number")
# else:
#     print("Enter number greater than 1")


"""23.Result of 10 students"""
# repetition= 0
# fail =0
# passed = 0
# distinction = 0
# while repetition < 10:
#     marks = int(input(f"Enter student {repetition+1} marks: "))
#     if 0 <= marks <= 100:
#         if marks >=75:
#             passed += 1
#             distinction += 1
#             repetition += 1
#         elif marks >= 35:
#             passed += 1
#             repetition += 1
#         else:
#             fail += 1
#             repetition += 1
#     else:
#         print("Invalid marks, try again.")
# print("Number of distinction students: ",distinction)
# print("Number of passed students: ",passed)
# print("Number of failed students: ",fail)


"""24. Step printing"""
# for i in range(1,6):
#     for k in range(1,i+1):
#         print(k,end="")
#     print()


"""25. Armstrong number"""
# num = int(input("Enter a positive integer: "))
# arm = 0
# length = 0
# copy_num = num
# if num > 0:
#     while copy_num !=0:
#         copy_num //= 10
#         length += 1
#     print(length)
#     for i in range(length):
#         arm = (num%10)**length + arm
#         num //= 10
#     print("Armstrong number is",arm)
# else:
#     print("Enter positive number.")


"""26. Second-largest Distinct number"""
# list = [10,20,40,100,60,90]
# largest = 0
# result = 0
# for i in list:
#     if i > largest :
#         result = largest
#         largest = i
#     elif i > result:
#         result = i
# print(result)


"""27. Perfect numbers"""
# num = int(input("Enter a number: "))
# for i in range(1,num+1):
#     result = 0
#     for k in range(1,i):
#         if i % k == 0:
#             result += k
#     if result == i:
#         print(i)


"""28. Unique digit pair sums up to target digit"""
# digit_list=[]
# result=[]
# num = int(input("Enter a number: "))
# target = int(input("Enter target: "))
# while num !=0 :
#     digit_list.append(num % 10)
#     num //= 10
# for i in digit_list:
#     for j in digit_list:
#         if i + j == target:
#             pair = (i,j)
#             result.append(pair)
# print(result)



"""29. Pascals triangle"""
# row = int(input("Enter number of rows: "))
# for i in range(row):
#     num = 1
#     print(" " * (row-i-1),end=" ")
#     for j in range(i+1):
#         print(num,end=" ")
#         num = num * (i-j)//(j+1)
#     print()

"""30. wap that searches fpor a given number in a list"""
a= int()