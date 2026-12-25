# try:
#     with open('pyfile.txt', 'r') as f:  

#         print(f.read())
# except FileNotFoundError :
#     print("entered file nor exist's")

num1 = int(input("pl enter a number you want to divide "))
num2 = int(input("pl enter on what no you want to divide "))
try:
    res = (num1/num2)    
    print(f"{res:.3f}")
except ZeroDivisionError:
    print("Entered denominator is 0")

