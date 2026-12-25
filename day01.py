                # DAY # 01
                # Task  01
# def welcome(name):
#     return f"Assalam u Alaikum {name}, Welcome to AI Engineering "

# print (welcome(input("Sir PL Enter your name:\n"))) 

                             # Task # 02
# def grade_check(O_marks):
#     per = (O_marks / 600)*100
#     if O_marks >= 240 :
#         return f"Pass {per:.2f}%"
#     elif O_marks < 240:
#         return f"Fail {per:.2f}%" # this .2f is the format specifier for fixing the decimal position 
# # print(grade_check(30))
# ahsan = grade_check(330)
# Waqas = grade_check(400)
# subhan = grade_check(270)
# israr = grade_check(560)
# ahmed = grade_check(450)
# aliyan = grade_check(208)

# print(f"\t ====Students Result==== \n Ahsan = {ahsan}\n waqas = {Waqas}\n Subhan = {subhan}\n Syed dost = {israr}\n Ahmed = {ahmed}\n aliyan = {aliyan} ")

            #DAY # 03 
# subjects = ['Maths', 'AI', 'English', 'Python' ]
# for sub in subjects:
#     print(f"I am learning {sub} ")

            #DAY # 04
# student = {
#     "name" : "Ubaidullah",
#     "level" : "Beginner",
#     "Goal": "AI Engineering"}
# print(f"Student name = {student["name"]} \n its goal is {student["Goal"]} \n he is {student["level"]}" )

            #DAY # 04
def day01_summary(naam,subjects):
    print(f"    -----Day # 01 is completed by----- {naam}")
    for s in subjects:
        print(f"Today I learn {s}")
day01_summary("Ubaidullah",["Functions","f-string","List","Dictionary"])