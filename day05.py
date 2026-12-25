# class student():
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     level = "beginner"
#     goal = "AI Engineering"
# s1 = student("Ubaidullah khawaja",20)
# print(s1.level)
# print(s1.name)
# print(s1.age)

class student:
    def __init__(self, name, age, level, goal):
        self.name = name
        self.age = age
        self.level = level
        self.goal = goal

    def introduce_self(self):
        print(f"The student name is {self.name}, and its age is {self.age} and at {self.level} level in {self.goal} ")
    
    
s1 = student("ubaid","20","inter","AI Engineering")
s2 = student("hashir","19","intermediate","medecal")
s1.introduce_self()
s2.introduce_self()
