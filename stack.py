"""1. create a list """
# a=[12,12,3,21,45,2343,23,34234]
# a.append(2133)
# print(a)


"""2. """
# word = "aazim"

# a = list(word)    
# b = " ".join(word) 
# print(word[4])  


"""3."""
# s=[]
# for i in range(1,5):
#     s.append(i*10)
# s.pop()
# s.pop()
# s.append(99)
# print(s)



"""4. balanced bracket"""
# def is_balanced(expr):
#     stack=[]
#     pairs={')':'(',']':'[','}':'{'}
#     for ch in exp:
#         stack.append(ch)
#         elif ch in ""
        


"""5."""
# from collections import deque
# q=deque()
# q.append("Ravi")
# q.append("Rav")
# q.append("Ra")
# print(q.popleft())
# print(q[0])
# while q:
#     print("now serving",q.popleft())


"""6. """
# names =["ravi","priya","aman"]
# marks=[72,35,88]
# cities=["patna","pune","panjati"]
# print(names[1],marks[1],cities[1])


"""8. """
# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
# s1 = student("Ravi", 72)
# print(s1.name,s1.marks)



"""9. """
# class student:
#     def __init__(self,name,marks):
#          self.name=name
#          self.marks=marks
# s1= student("Ravi",72)
# s2= student("priya",35)
# print(s1.name)
# print(s2.name)
# s2.marks=40
# print(s1.marks)


""""10. """
# class student:
#     def __init__(self,name,marks):
#          self.name=name
#          self.marks=marks
#     def greet(self):
#         print("hi,i am", self.name)
#     def add_bonus(self,points):
#             self.marks=self.marks+points
# s1=student("ravui,",72)
# s1.greet()
# s1.add_bonus(10)
# print(s1.marks)


"""11. """
# class counter:
#     def __init__(self):
#         self.count=0 
#     def tick(self):
#         self.count=self.count+1
# a=counter()
# b=counter()
# a.tick()
# a.tick()
# b.tick()
# print(a.count,b.count)


"""12. """
# class student:
#     college="sunrise institute"

#     def __init__(self,name,roll):
#         self.name=name
#         self.roll=roll
# s1=student("aarav",101)
# s2=student("arnav",102)
# print(s1.name,s1.college)
# print(s2.name,s2.college)


"""13. """
class student:
    count=0
    def __init__(self,name):
        self.name=name
        student.count+=1
student("a")
student("as")
student("b")
print(student.count)