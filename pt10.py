a = int(input("Enter a number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))

if a>b and a>c:
    print(a, "is the greatest number")
elif b>c and b>a:
    print(b, "is the greatest number")
else:
    print(c, "is the greatest number")