"""1. Reverse number""" #reverse the number
# n = int(input("Enter the number: "))
# a = 0
# x = len(str(abs(n)))
# for i in range(x):
#     a = n % 10 * 10 ** (x - i - 1) + a
#     n =n // 10
# print("Reverse of given number is",a)

"""2. Claude""" #rev no by claude
# n = input("Enter the number: ")
# handle negative numbers: keep the sign at the front
# sign = ""
# if n.startswith("-"):
#     sign = "-"
#     n = n[1:]


"""3. same meth rev no"""#345 543
# rev = ""
# for digit in n:
#     rev = digit + rev   # put each new digit in FRONT of what we have so far

# print("Reverse of given number is", sign + rev)



"""4. Prime number"""#find prine
# x = int(input("Enter a number: "))
# a = 0
# for i in range(2,x):
#     if x % i == 0:
#         a = a + 1
# if a == 0:
#     print(x,"is a Prime number")
# else:
#     print(x,"is not a Prime number")




"""5. Calculator"""#input for + - */
# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))
# c=int(input("1. Addition \n2. Subtraction \n3. Multiplication \n4. Division \nEnter your choice: "))
# if c==1:
#     print(a+b)
# elif c==2:
#     print(a-c)
# elif c==3:
#     print(a*b)
# elif c==4:
#     if b != 0:
#         print(a/b)
#     else:
#         print("Cannot divide by zero")
# else:
#     print("Invalid choice.")



"""6. Rock paper scissors"""#random uses Creating rock paper scissors game
# import random #importing random to randomize the choice
# user = 0
# computer = 0

# #will run the code untill any one has 3 points
# while (user<3 and computer<3) :
#     user_choise = int(input("1. Rock \n2. Paper \n3. Scissors \n \nEnter your choice: "))
#     list=["Rock","Paper","Scissors"]

#     if 0<user_choise<4: #input number shoild be between 0 and 4
#         print("You choose:",list[user_choise-1])
#         computer_choice=random.randint(1,3)
#         print("Computer choise:",list[computer_choice-1])
#         if user_choise==computer_choice:
#             print("Draw")
#             print()
#         elif (user_choise==1 and computer_choice==3) or (user_choise==2 and computer_choice==1) or (user_choise==3 and computer_choice==2):
#             print("You win the round")
#             print()
#             user += 1
#         else:
#             print("You lost the round")
#             print()
#             computer += 1
#     elif user_choise==0: #when you enter 0 the game will stop
#         break
#     else:
#         print("Invalid choise!")
#         print()
# print(f"Score-> User: {user} || Computer: {computer}") #print the final score
        
# if user == 3:
#     print("You won the match")
# elif computer == 3:
#     print("You lost the match")

# else : #when game is stopped between
#     print("Match interepted")



 """7. Lucky draw"""# random no
# import random
# a=int(input("Enter a number between 1-10: "))
# b=random.randint(1,10)
# print("Computer choose:",b)
# if a==b:
#     print("You won!")
# else:
#     print("You lost!")


"""
Check temprature change
Reverse and comparision
login status
checking whether field empty
discount calculator
check voting eligiblity
account abandoned
password strength checker
"""

