#write a code for taking a input from user, if age > 18 print adult. age>50, print old. if age 18 print teen.
age = int(input("Enter your age: "))

if age > 50:
    print("Old")
elif age > 18:
    print("Adult")
elif age == 18:
    print("Teen")
else:
    print("Not adult yet")
