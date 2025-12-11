# if (1==1):
#     print("hello")
# else:
#     print("else condition")

# if (1==1):
#     print("if condition")
# elif(1>10):
#     print("elif condition")
# elif (1<10):
#     print("2nd else condition")
# else:
#     print("else")

# Percentage = 0
# if(Percentage>100 or Percentage<0):
#     print("invalid")
# elif(Percentage<=100 and Percentage>=80):
#     print("Distinction")
# elif(Percentage<80 and Percentage>=70):
#     print("First Division")
# elif(Percentage<70 and Percentage>=60):
#     print("Second Division")
# elif((Percentage<60 and Percentage>=50)):
#     print("Third Division")
# else:
#     print("fail")

Percentage = input("Enter your percentage")
if(Percentage.islapha()):
    print("percentage cannot contain letters")
else:
    Percentage = float(Percentage)
Percentage=85
if(Percentage>100 or Percentage<0):
    print("invalid")
elif(Percentage<=100 and Percentage>=80):
    print("Distinction")
elif(Percentage<80 and Percentage>=70):
    print("First Division")
elif(Percentage<70 and Percentage>=60):
    print("Second Division")
elif((Percentage<60 and Percentage>=50)):
    print("Third Division")
else:
    print("fail")