s1 = int(input("Enter s1 Marks:"))
s2 = int(input("Enter s2 Marks:"))
s3 = int(input("Enter s3 Marks:"))
s4 = int(input("Enter s4 Marks:"))
s5 = int(input("Enter s5 Marks:"))

total = s1 + s2 + s3 +s4 + s5
print("Total of your marks=",total)

average = total/5
print("Average of Marks=",average)

percentage = total/500*100
print("Percentage Earned=",percentage)

if percentage>35:
    print("Promoted")
else:
    print("Fail")