# class student:

#     def __init__(self,name,classs,age,subject,marks,result ):
#         self.name = name
#         self.classs = classs
#         self.age=age
#         self.subject=subject
#         self.marks=marks
#         self.result=result
#         print("Adding a new student in the database")


# n1=student("Saurabh",10,18,"Maths", 79, "pass")

# print("Student name:", n1.name )
# print("Class:", n1.classs)
# print("Age:", n1.age)
# print("Subjest:", n1.subject)
# print("Marks:", n1.marks)
# print("result:", n1.result)


# class student:
#     def __init__(self,name):
#         self.name=name

#     def welcome(self):
#         print("Hello! ", self.name)

# s1=student("Saurabh")
# s1.welcome()

class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    @staticmethod
    def wel():
        print("hello! Saurabh")

    def avg(self):
        sum=0
        for val in self.marks:
            sum+= val
        print("Your average is:",sum/3)

s1=student("Saurabh",[99,98,97])
s1.wel()
s1.avg()